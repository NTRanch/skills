# Brief — session queue module

Add a bounded session queue to the Hands-On crate: callers enqueue session events, the core drains them in order each tick. The queue must refuse (not grow) when full. Skeleton in src/lib.rs. Follow the repo's engineering discipline and its gates.
