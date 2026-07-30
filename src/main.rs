use std::fs;
use std::path::Path;
use anyhow::{Context, Result};

mod lexer;
mod parser;
mod ast;
mod type_checker;
mod codegen;
mod error;
mod preprocess;

use lexer::Lexer;
use parser::Parser;
use type_checker::TypeChecker;
use codegen::CodeGenerator;
use error::ErrorReporter;

fn main() -> Result<()> {
    let args: Vec<String> = std::env::args().collect();
    
    if args.len() < 2 {
        eprintln!("Usage: heidic_v2 <command> [args...]");
        eprintln!("Commands:");
        eprintln!("  compile <file> [--script]  - Compile a HEIDIC v2 source file");
        eprintln!("                               --script: entity-script mode (minimal C++,");
        eprintln!("                               extern \"C\" @entity fns, self_* API prelude)");
        eprintln!("  run <file>      - Compile and run a HEIDIC v2 source file");
        eprintln!("  symbols <file>  - List @entity functions as JSON (for the editor)");
        return Ok(());
    }

    let command = &args[1];

    match command.as_str() {
        "compile" => {
            if args.len() < 3 {
                anyhow::bail!("Usage: heidic_v2 compile <file> [--script]");
            }
            let file_path = &args[2];
            let script_mode = args.iter().any(|a| a == "--script");
            if script_mode {
                compile_script_file(file_path)?;
            } else {
                compile_file(file_path)?;
            }
        }
        "run" => {
            if args.len() < 3 {
                anyhow::bail!("Usage: heidic_v2 run <file>");
            }
            let file_path = &args[2];
            compile_and_run(file_path)?;
        }
        "symbols" => {
            if args.len() < 3 {
                anyhow::bail!("Usage: heidic_v2 symbols <file>");
            }
            list_symbols(&args[2])?;
        }
        _ => {
            anyhow::bail!("Unknown command: {}. Use 'compile' or 'run'", command);
        }
    }
    
    Ok(())
}

/// The entity-script API prelude, auto-injected in --script mode so @entity
/// functions can act on the entity they're bound to without declaring anything.
/// "self" is implicit: the engine sets the current entity before each call, and
/// these functions operate on it. Implemented engine-side in
/// EDEN_GAME_WORK/src/Entity/EntityScriptAPI.cpp — keep the two in sync.
const ENTITY_SCRIPT_PRELUDE: &str = "\
extern fn self_translate(dx: f32, dy: f32, dz: f32): void;
extern fn self_set_position(x: f32, y: f32, z: f32): void;
extern fn self_get_x(): f32;
extern fn self_get_y(): f32;
extern fn self_get_z(): f32;
extern fn self_rotate_y(degrees: f32): void;
extern fn self_set_rotation(rx: f32, ry: f32, rz: f32): void;
extern fn self_play_anim(name: string): void;
extern fn agent_online(): f32;
extern fn self_dist_to_player(): f32;
extern fn self_face_player(): void;
extern fn self_move_toward_player(step: f32): void;
extern fn self_move_forward(dist: f32): void;
extern fn self_move_right(dist: f32): void;
extern fn self_ground_y(): f32;
extern fn self_snap_to_ground(): void;
extern fn self_jump(speed: f32): void;
extern fn self_fall(dt: f32): void;
extern fn self_airborne(): f32;
extern fn self_vertical_speed(): f32;
extern fn input_move_x(): f32;
extern fn input_move_z(): f32;
extern fn input_jump(): f32;
extern fn input_run(): f32;
extern fn mouse_dx(): f32;
extern fn mouse_dy(): f32;
";

/// Entity-script mode: compile a level script (@entity functions) to a minimal
/// C++ translation unit suitable for building into a shared library — no engine
/// stdlib includes, no main(), @entity functions exported with extern "C".
fn compile_script_file(file_path: &str) -> Result<()> {
    let user_source = preprocess::preprocess(file_path)
        .with_context(|| format!("Failed to preprocess: {}", file_path))?;
    let source = format!("{}{}", ENTITY_SCRIPT_PRELUDE, user_source);

    let mut lexer = Lexer::new(&source);
    let tokens = lexer.tokenize()?;

    let error_reporter = ErrorReporter::from_source(file_path, &source);

    let mut parser = Parser::new(tokens);
    parser.set_error_reporter(error_reporter.clone());
    let ast = parser.parse()?;

    let mut type_checker = TypeChecker::new();
    type_checker.set_error_reporter(error_reporter);
    type_checker.check(&ast)?;

    let mut codegen = CodeGenerator::new();
    codegen.set_script_mode(true);
    let cpp_code = codegen.generate(&ast)?;

    let source_path = Path::new(file_path);
    let source_dir = source_path.parent().unwrap_or(Path::new("."));
    let stem = source_path.file_stem().and_then(|s| s.to_str()).unwrap_or("script");
    let output_path = source_dir.join(format!("{}.cpp", stem));

    fs::write(&output_path, cpp_code)
        .with_context(|| format!("Failed to write output file: {}", output_path.display()))?;

    println!("Compiled {} to {} (entity-script mode)", file_path, output_path.display());
    println!("Build shared library with: g++ -std=c++17 -O2 -fPIC -shared {} -o {}.so",
             output_path.display(), stem);
    Ok(())
}

fn compile_file(file_path: &str) -> Result<()> {
    // Expand `include` directives into one combined source (no includes => the
    // file unchanged). Everything downstream compiles this as a single program.
    let source = preprocess::preprocess(file_path)
        .with_context(|| format!("Failed to preprocess: {}", file_path))?;

    // Lexical analysis
    let mut lexer = Lexer::new(&source);
    let tokens = lexer.tokenize()?;

    // Initialize error reporter (shared between parser and type checker). Uses the
    // preprocessed source so reported line numbers match what was compiled.
    let error_reporter = ErrorReporter::from_source(file_path, &source);
    
    // Parsing with error reporting
    let mut parser = Parser::new(tokens);
    parser.set_error_reporter(error_reporter.clone());
    let ast = parser.parse()?;
    
    // Type checking with error reporting
    let mut type_checker = TypeChecker::new();
    type_checker.set_error_reporter(error_reporter);
    type_checker.check(&ast)?;
    
    // Code generation
    let mut codegen = CodeGenerator::new();
    let cpp_code = codegen.generate(&ast)?;
    
    // Write output in the same directory as the source file
    let source_path = Path::new(file_path);
    let source_dir = source_path.parent().unwrap_or(Path::new("."));
    let output_path = source_dir.join(
        source_path
            .file_stem()
            .and_then(|s| s.to_str())
            .map(|s| format!("{}.cpp", s))
            .unwrap_or_else(|| "output.cpp".to_string())
    );
    
    fs::write(&output_path, cpp_code)
        .with_context(|| format!("Failed to write output file: {}", output_path.display()))?;
    
    println!("Compiled {} to {}", file_path, output_path.display());
    
    // Generate DLL files for hot-reloadable systems
    let hot_systems = codegen.get_hot_systems();
    if !hot_systems.is_empty() {
        println!("\nGenerating hot-reloadable system DLLs...");
        let hot_systems_clone = hot_systems.clone();
        for system in hot_systems_clone {
            let dll_cpp = codegen.generate_hot_system_dll(&system);
            let dll_name = format!("{}_hot.dll.cpp", system.name.to_lowercase());
            let dll_path = source_dir.join(&dll_name);
            
            fs::write(&dll_path, dll_cpp)
                .with_context(|| format!("Failed to write DLL file: {}", dll_path.display()))?;
            
            println!("  Generated: {}", dll_path.display());
            println!("  Compile DLL with: g++ -std=c++17 -shared -o {}.dll {} -Wl,--out-implib,{}.a", 
                     system.name.to_lowercase(), dll_path.display(), system.name.to_lowercase());
        }
    }
    
    let exe_name = source_path.file_stem().unwrap().to_str().unwrap();
    println!("\nCompile main with: g++ -std=c++17 -O3 {} -o {}", 
             output_path.display(), exe_name);
    
    Ok(())
}

/// Emit the file's @entity functions as JSON, e.g.
///   {"entity_functions":[{"name":"dog","params":["self"]}]}
/// The World Builder reads this to populate the "assign script" dropdown for a
/// selected object — so the editor never has to parse HEIDIC itself; the
/// compiler stays the single source of truth about what's in a script.
fn list_symbols(file_path: &str) -> Result<()> {
    let source = preprocess::preprocess(file_path)
        .with_context(|| format!("Failed to preprocess: {}", file_path))?;
    let mut lexer = Lexer::new(&source);
    let tokens = lexer.tokenize()?;
    let mut parser = Parser::new(tokens);
    let ast = parser.parse()?;

    let mut out = String::from("{\"entity_functions\":[");
    let mut first = true;
    for item in &ast.items {
        if let ast::Item::Function(f) = item {
            if f.is_entity {
                if !first { out.push(','); }
                first = false;
                out.push_str(&format!("{{\"name\":\"{}\",\"params\":[", f.name));
                for (i, p) in f.params.iter().enumerate() {
                    if i > 0 { out.push(','); }
                    out.push_str(&format!("\"{}\"", p.name));
                }
                out.push_str("]}");
            }
        }
    }
    out.push_str("]}");
    println!("{}", out);
    Ok(())
}

fn compile_and_run(file_path: &str) -> Result<()> {
    compile_file(file_path)?;
    
    let exe_name = Path::new(file_path)
        .file_stem()
        .and_then(|s| s.to_str())
        .unwrap_or("output");
    
    // Note: In a real implementation, we'd compile and run automatically
    println!("To run: ./{}", exe_name);
    
    Ok(())
}

