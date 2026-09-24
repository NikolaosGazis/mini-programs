# 100 Project Ideas — Roadmap

Ordered roughly by difficulty. Earlier projects are reused as building blocks later
(e.g. the Bloom filter in #24 feeds the crawler in #51, which feeds the search engine in #97).

Legend: **[Py]** Python · **[C]** C · **[Any]** your choice

---

## Level 1 — Solid Foundations (skip anything you find trivial)

1. **SQLite Todo CLI** [Py] — `argparse` subcommands, `sqlite3` persistence, full `pytest` suite.
2. **Password Toolkit** [Py] — entropy-based strength scoring, secure generator (`secrets`), breach check via the HIBP k-anonymity range API.
3. **Markdown → HTML Converter** [Py] — headings, lists, emphasis, code blocks using a line-based state machine instead of regex soup.
4. **File Deduplicator** [Py] — walk a tree, hash files in chunks (SHA-256), group duplicates, optional hard-link replacement.
5. **Log Analyzer** [Py] — parse nginx/Apache logs: top IPs, status codes, requests-per-minute histogram, anomaly flagging.
6. **CSV → SQL/JSON Converter** [Py] — automatic column type inference, generates `CREATE TABLE` + `INSERT`s.
7. **Game of Life (terminal)** [C] — `curses`, toroidal wrap, load patterns from RLE files.
8. **Wordle Clone + Solver** [Py] — solver chooses guesses that maximize expected information (entropy).
9. **Sudoku Solver** [Py/C] — plain backtracking, then add constraint propagation; benchmark the difference.
10. **Unit Converter with Dimensional Analysis** [Py] — track base dimensions so `m/s * s = m`; reject `m + s`.
11. **Classical Cipher Cracker** [Py] — Caesar/Vigenère encryption + automatic breaking with frequency analysis and chi-squared.
12. **Bank Ledger Simulator** [Py] — OOP accounts, transaction log, atomic transfers with rollback, custom exceptions.
13. **`tree` Clone** [C] — `opendir`/`readdir`, recursion, depth limit, file sizes, colored output.
14. **Big Integer Library** [C] — add/sub/mul/divmod on arbitrary-length numbers; compute `1000!` and `2^10000`.
15. **Time Tracker CLI** [Py] — start/stop per project, weekly reports, export to CSV, plot with matplotlib.

## Level 2 — Data Structures & Algorithms From Scratch

16. **Vector + HashMap in C** [C] — dynamic resizing, open addressing, benchmark performance vs load factor.
17. **LRU Cache** [Py/C] — hash map + doubly linked list, O(1) get/put, property-based tests.
18. **Trie Autocomplete** [Py] — rank suggestions by word frequency from a real corpus.
19. **Binary Heap + Dijkstra** [Py] — shortest paths on a real road network (OpenStreetMap extract).
20. **Pathfinding Visualizer** [Py] — `pygame` grid, walls/weights, animate BFS vs Dijkstra vs A*.
21. **Maze Generator & Solver** [Py] — recursive backtracker, Kruskal, Prim; export to PNG.
22. **Sorting Benchmark Lab** [Py/C] — 10 algorithms, plot runtime vs n, empirically verify Big-O.
23. **Huffman Compressor** [C] — bit-level I/O, header with code table, round-trip tests on real files.
24. **Bloom Filter** [Py] — configurable false-positive rate; measure it empirically vs theory.
25. **AVL / Red-Black Tree** [C] — insert/delete with rotations; dump states to Graphviz for visualization.
26. **Skip List** [C] — probabilistic balancing; benchmark against your balanced BST.
27. **Union-Find + Percolation** [Py] — Monte Carlo estimate of the percolation threshold; Kruskal's MST.
28. **`diff` Clone** [Py] — Myers' diff algorithm, unified-diff output compatible with `patch`.
29. **Rope Text Buffer** [C] — rope-based insert/delete; compare with naive string edits on large files.
30. **Dependency Resolver** [Py] — topological sort, cycle detection (Tarjan SCC) for a mini package manager.

## Level 3 — Systems Programming

31. **Your Own `malloc`** [C] — free lists, first/best fit, block splitting & coalescing, `sbrk`/`mmap`.
32. **Unix Shell** [C] — `fork`/`exec`/`waitpid`, pipes, redirection, background jobs, `SIGINT` handling.
33. **Coreutils Clones** [C] — `cat`, `wc`, `grep`, `ls -la` respecting POSIX flags.
34. **Hexdump + ELF Parser** [C] — inspect binaries, print ELF headers, sections, and symbol tables.
35. **Thread Pool** [C] — pthreads, condition variables, work queue; parallel file hashing.
36. **Race Condition Lab** [C] — bounded buffer producer/consumer; reproduce a race, then fix with mutex/semaphores.
37. **Leak Detector** [C] — intercept `malloc`/`free` via `LD_PRELOAD`, report leaks with call sites at exit.
38. **Terminal Text Editor** [C] — raw mode, scrolling, search, syntax highlighting (kilo-style).
39. **`top` Clone** [C] — read `/proc`, CPU/memory per process, sortable live view.
40. **File Watcher** [C] — `inotify`-based; rerun a command when files change (like `entr`).
41. **Log-Structured KV Store** [C/Py] — append-only log, in-memory index, compaction (Bitcask design).
42. **Archive Format** [C] — tar-like packer/unpacker with CRC32 checksums and permissions.
43. **Green Threads** [C] — cooperative coroutines with `ucontext`, round-robin scheduler.
44. **CHIP-8 Emulator** [C] — SDL display, timers, input; runs classic ROMs.
45. **OS Scheduling Simulator** [Py/C] — CPU (FCFS, SJF, RR, MLFQ) and page replacement (FIFO, LRU, Clock) with stats & charts.

## Level 4 — Networking

46. **Multi-client Chat Server** [C] — TCP sockets, `poll()`, nicknames, private messages.
47. **HTTP/1.1 Server** [C] — raw sockets, static files, MIME types, keep-alive, then make it concurrent.
48. **HTTP Client** [Py] — no `requests`; handle chunked encoding, redirects, TLS via `ssl`.
49. **Async Port Scanner** [Py] — `asyncio` connect scan, banner grabbing (only on hosts you own).
50. **DNS Resolver** [Py] — build UDP packets by hand, iterative resolution starting from root servers.
51. **Polite Web Crawler** [Py] — `asyncio`, `robots.txt`, rate limiting, dedup via your Bloom filter (#24).
52. **Reverse Proxy / Load Balancer** [Py/C] — round-robin & least-connections, health checks.
53. **Rate Limiter** [Py] — token bucket + sliding window as HTTP middleware, load-tested.
54. **Packet Sniffer** [C] — raw sockets; decode Ethernet, IPv4, TCP, UDP headers.
55. **Reliable UDP File Transfer** [C] — sequence numbers, ACKs, retransmission, sliding window.
56. **WebSocket Server** [Py] — RFC 6455 handshake & framing from scratch; shared drawing board demo.
57. **P2P File Sharing** [Py] — tracker, chunked parallel downloads, hash verification.
58. **BitTorrent Client** [Py] — bencode parser, tracker protocol, peer wire protocol; downloads a real Linux ISO.

## Level 5 — Parsers, Interpreters & Compilers

59. **Expression Calculator** [Py] — tokenizer, shunting-yard → RPN, variables and functions.
60. **JSON Parser** [C] — recursive descent, precise line/column error messages.
61. **Regex Engine** [C] — Thompson NFA construction supporting `. * + ? | ()`.
62. **Brainfuck Compiler** [C] — interpreter first, then compile to C or x86-64 assembly.
63. **Lisp Interpreter** [Py] — Scheme subset with closures, `define`, `lambda`, tail-call optimization.
64. **Tree-Walking Interpreter** [Any] — your own language (Crafting Interpreters, part I).
65. **Bytecode VM** [C] — stack VM + mark-and-sweep GC for the same language (part II).
66. **Assembler + CPU Emulator** [C] — design a toy 8-bit ISA (or LC-3), write an assembler and emulator.
67. **SQL Engine over CSV** [Py] — parser, `SELECT/WHERE/JOIN/GROUP BY`, simple query planner.
68. **Static Site Generator** [Py] — your own template engine + your Markdown converter (#3).
69. **Garbage Collector** [C] — mark-and-sweep for a small object system; then add generations.
70. **C-subset Compiler** [C] — compile to x86-64 assembly (chibicc-style) and self-test.

## Level 6 — Data, Math & ML From Scratch

71. **Linear Algebra Library** [Py/C] — matrix ops, LU decomposition, Gaussian elimination; validate against NumPy.
72. **Regression From Scratch** [Py] — linear & logistic regression with gradient descent; compare to scikit-learn.
73. **Classic ML From Scratch** [Py] — k-means, KNN, CART decision tree; apply to `academy_analysis` data.
74. **Neural Network (NumPy only)** [Py] — backprop by hand, train on MNIST to >95%.
75. **Autograd Engine** [Py] — reverse-mode autodiff (micrograd-style); build an MLP on top.
76. **Spam Classifier** [Py] — TF-IDF + Naive Bayes; precision/recall, confusion matrix, ROC curve.
77. **Recommender System** [Py] — matrix factorization collaborative filtering on MovieLens.
78. **Image Processing Toolkit** [Py/C] — convolution, blur, Sobel, Canny edge detection — no OpenCV.
79. **Seam Carving** [Py] — content-aware image resizing via dynamic programming.
80. **Monte Carlo Finance** [Py] — option pricing vs Black-Scholes, variance reduction techniques.
81. **TSP Optimizer** [Py] — genetic algorithm vs simulated annealing vs 2-opt, animated.
82. **Char-level GPT** [Py] — tiny transformer in PyTorch trained on a text corpus; understand attention.

## Level 7 — Simulation, Graphics & Games

83. **Gomoku AI** [C] — upgrade `gomoku.c` with minimax + alpha-beta + threat-based heuristics.
84. **Chess Engine** [C] — bitboards, alpha-beta, transposition tables, UCI protocol; play it in a GUI.
85. **2D Physics Engine** [C/Py] — rigid bodies, SAT collision detection, impulse resolution.
86. **Ray Tracer** [C] — "Ray Tracing in One Weekend", then add multithreading and a BVH.
87. **Software Rasterizer** [C] — render OBJ models with z-buffer and shading, no OpenGL.
88. **Fluid Simulation** [C/Py] — Stam's stable fluids or SPH, real-time visualization.
89. **N-Body Simulation** [C] — Barnes-Hut quadtree for O(n log n) gravity.
90. **Networked Multiplayer Game** [Any] — authoritative server, client-side prediction, lag compensation.

## Level 8 — Capstones (portfolio / thesis-grade)

91. **Raft KV Store** [Any] — leader election, log replication, tested under simulated network partitions.
92. **Relational Database** [C] — B+tree pager, SQL parser, write-ahead log, transactions.
93. **Container Runtime** [C] — namespaces, cgroups, `pivot_root`; a minimal `docker run`.
94. **Git Clone** [Py/C] — object store, zlib, commits/trees/blobs, `log`, `checkout`, basic merge.
95. **Hobby OS Kernel** [C] — boot, interrupts, paging, keyboard driver (or work through the xv6 labs).
96. **Blockchain** [Py] — proof-of-work, digital signatures, UTXO model, P2P gossip.
97. **Search Engine** [Py] — crawler (#51) + inverted index + BM25 ranking + web UI.
98. **Userspace TCP/IP Stack** [C] — TUN device, ARP, IPv4, ICMP, TCP handshake and retransmits.
99. **MapReduce Framework** [Any] — coordinator/workers across processes with fault tolerance (MIT 6.5840 style).
100. **JIT Compiler** [C] — compile hot bytecode from your VM (#65) to machine code in executable `mmap` pages.

---

## Tips to make the repo stand out

- Give each larger project its own folder with a `README.md` (what it does, how to run, what you learned).
- Add tests (`pytest` / a `Makefile test` target) and a GitHub Actions workflow that runs them.
- Include benchmarks and charts where relevant — they show you understand the trade-offs.
- Write a short "design decisions" section for Level 5+ projects; that's what interviewers ask about.
