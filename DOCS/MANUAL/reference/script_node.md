# script node

**Program structure** · Built (step 1, Dec 13 2026)

```
Script node (in LIME's Node Graph)
```

The **Script** tile (the sheet of paper) on the Node Graph's scene page makes a node and its file, `<project>/scripts/script1.hd`, opened in Windows > Code with a starter action in it. Rename the node and the file is renamed too. Double-click the node to open the script. Wire the node's bottom pin to an object's top pin: the object gets the script's action (if the script has several, you pick one from a list). Right-click the wire, or drag it off, to take the action away. A script with a mistake turns its node **red**, with the line number on it.

## Remarks

- The wire and Attributes > Action are the same thing, drawn two ways: change one and the other follows.
- Deleting the node never deletes the script file.
- The graph only shows and connects; the code is always in the .hd file.

## Example

```
1. Node Graph, scene page: click the Script tile.  -> script1, open in Windows > Code
2. Rename the node: bouncer.                        -> scripts/bouncer.hd
3. Write the action in it, save.
4. Wire bouncer's bottom pin to the box's top pin.
5. F8 - the box runs bouncer.
```

## See also

[action](action.md) · [Attributes > Action](attributes_action.md)

---
[Contents](../00_contents.md)
