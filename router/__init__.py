"""On-demand model router prototype for the Open-Weight Model Atlas (pilot, not frozen).

See docs/router_design.md. Pieces:
  tree.py    decision tree (area -> sub-area -> ordered candidates) from taxonomy + atlas/catalog
  decide.py  router model (Julia-1 typed decisions) with a keyword fallback
  memory.py  free-memory probe and memory-aware fallback selection
  serve.py   load-on-demand llama.cpp server (start, query, stop)
  cli.py     end-to-end: prompt -> route -> load -> answer -> unload
"""
