// HEIDIC source preprocessor: `include` expansion.
//
// A level's code is split across several .hd files (an entry-point level script
// that pulls in camera.hd, npcs.hd, ...). HEIDIC itself has no module system, so
// before lexing we splice included files inline into one combined source that
// the rest of the pipeline compiles as a single program — the correct model for
// a level, whose scripts share one runtime namespace.
//
// Directive syntax (must be the whole line, optional leading indentation):
//     include "relative/path.hd"
// Paths resolve relative to the file that contains the directive. Inclusion is
// once-only (a file reached twice is spliced once), which also makes diamond
// includes and cycles safe — no duplicate definitions, no infinite recursion.

use std::collections::HashSet;
use std::fs;
use std::path::{Path, PathBuf};
use anyhow::{Result, Context, bail};

/// Expand all `include` directives starting from `entry`, returning the combined
/// source. A file with no includes returns unchanged, so line numbers are exact
/// for the common single-file case.
pub fn preprocess(entry: &str) -> Result<String> {
    let mut out = String::new();
    let mut included: HashSet<PathBuf> = HashSet::new();
    expand(Path::new(entry), &mut out, &mut included)?;
    Ok(out)
}

fn expand(path: &Path, out: &mut String, included: &mut HashSet<PathBuf>) -> Result<()> {
    // Canonicalize so the same file reached via different relative paths dedups
    // to a single inclusion.
    let canonical = fs::canonicalize(path)
        .with_context(|| format!("include: cannot find '{}'", path.display()))?;
    if !included.insert(canonical.clone()) {
        return Ok(()); // already spliced — skip (also breaks include cycles)
    }

    let src = fs::read_to_string(&canonical)
        .with_context(|| format!("include: failed to read '{}'", canonical.display()))?;
    let dir = canonical.parent().unwrap_or_else(|| Path::new("."));

    for (i, line) in src.lines().enumerate() {
        match parse_include(line) {
            Some(rel) => {
                if rel.is_empty() {
                    bail!("{}:{}: empty include path", canonical.display(), i + 1);
                }
                let inc = dir.join(rel);
                expand(&inc, out, included).with_context(|| {
                    format!("included from {}:{} (include \"{}\")",
                            canonical.display(), i + 1, rel)
                })?;
            }
            None => {
                out.push_str(line);
                out.push('\n');
            }
        }
    }
    Ok(())
}

/// Match a line that is exactly `include "path"` (optional indentation, optional
/// trailing whitespace/comment after the closing quote). Returns the quoted path.
/// A leading `include` that isn't followed by whitespace + a string (e.g. an
/// identifier like `included`, or `include = 5`) does not match, so the directive
/// can't collide with ordinary code.
fn parse_include(line: &str) -> Option<&str> {
    let rest = line.trim_start().strip_prefix("include")?;
    // Require whitespace after the keyword so `included_thing` doesn't match.
    if !rest.starts_with(|c: char| c.is_whitespace()) {
        return None;
    }
    let rest = rest.trim_start().strip_prefix('"')?;
    let end = rest.find('"')?;
    Some(&rest[..end])
}
