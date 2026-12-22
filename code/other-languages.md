# The tree guard in other languages

In JS/TS, enforce the same rules with dependency-cruiser, and in Java with ArchUnit.

**In Rust**, the compiler enforces the import rules. Make the project a Cargo workspace where the trunk and every node are separate crates. A branch's `Cargo.toml` lists only `trunk` and its direct children as project dependencies, so a sideways import doesn't compile. The wiring is the binary crate that depends on the top-level branches. Start each crate's `lib.rs` with `//! B2 Price`, and check in review that no branch adds a sibling to its `Cargo.toml`. For coordinates, put this macro in the trunk crate and use it in log and error messages:

```rust
/// Coordinate of the calling line, e.g. B2/branches/price/src/lib.rs:42
#[macro_export]
macro_rules! at {
    ($node:expr) => { format!("{}/{}:{}", $node, file!(), line!()) };
}
```
