# Neacat — Graph Traversal Simulations

An interactive website to visualise graph algorithms: breadth-first search, depth-first search and Dijkstra's algorithm.

**Try it online:** https://cath17pham.github.io/neacat/

## What it does

Pick an algorithm, choose a graph and a start vertex, then run the simulation step by step or let it play. You can slow it down, pause, restart, and watch exactly what the algorithm is doing:

- **Breadth-first search (BFS)** — explores level by level, using a queue
- **Depth-first search (DFS)** — goes deep first, using a stack
- **Dijkstra's algorithm** — shortest paths on weighted graphs, using a priority queue, with distances shown as they update

The page shows the pseudocode next to the graph, highlights visited vertices, and displays the queue, stack or priority queue live, so it is easy to follow how each algorithm moves.

## This project

Neacat was first built in 2025 as a Django web application, with JavaScript, HTML/CSS and vis-network for the graph display, and graphs stored in a database.

The live version is a static web page. The same graphs are embedded in the page, the drawing is done with SVG, and there are no external dependencies, so it loads fast and works anywhere.

The original Django code is kept in this repository unchanged. The static version is the `index.html` file at the root, published with GitHub Pages.

## Author

Catherine Pham — Mathematics & Computer Science, École Polytechnique
[github.com/cath17pham](https://github.com/cath17pham) · [cath17pham.github.io](https://cath17pham.github.io/)

Copyright © 2026 Catherine Pham
