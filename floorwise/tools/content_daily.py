"""Daily reads, added by the scheduled Floorwise routine (two a day, like Kernels).
Format matches WEEKLY in content.py:
  ("YYYY-MM-DD", "slug", "Topic", "Read title", "Author", [
      ("Idea title", "Body, 1-4 sentences, max 400 chars.", "exact phrase from body", "Source"),
      ...3 ideas...
  ]),
Append new entries at the end. Run python3 tools/build.py afterwards."""
DAILY = [
("2026-12-17", "broken-windows", "Loss Prevention", "Fix the broken windows", "James Q. Wilson and George L. Kelling", [
    ("Disorder sends a signal", "Wilson and Kelling argued that one broken window left unrepaired tells people nobody is in charge, and more damage follows. In a shop, a torn display or a pile of empty packaging sends the same message. Clear signs of neglect the moment you spot them.", "Clear signs of neglect the moment you spot them", "James Q. Wilson and George L. Kelling, \"Broken Windows\", The Atlantic, 1982"),
    ("Small things first", "The article's point is that minor disorder, left alone, invites bigger problems. Make tidying, facing up and removing stripped packaging part of every walk of the floor, not a job for closing time.", "not a job for closing time", "James Q. Wilson and George L. Kelling, \"Broken Windows\", The Atlantic, 1982"),
    ("Be seen on the floor", "The idea grew from a foot patrol study in Newark, where residents felt safer when officers walked the streets. On the shop floor, visible staff who greet people and keep the space cared for show that someone is watching.", "show that someone is watching", "James Q. Wilson and George L. Kelling, \"Broken Windows\", The Atlantic, 1982"),
]),
("2026-12-17", "resilient-enterprise", "Supply Chain", "Plan before the disruption", "Yossi Sheffi", [
    ("Recovery starts before the crisis", "Sheffi argues that how a firm copes with a shock depends more on choices made beforehand than on what it does during it. List the lines you could not trade without and agree now what you would do if they stopped arriving.", "List the lines you could not trade without", "Yossi Sheffi, The Resilient Enterprise (2005)"),
    ("Speed wins the scarce supply", "When a fire hit a Philips chip plant in 2000, Nokia spotted the problem fast, escalated it and secured alternative supply. Ericsson had no plan B and suffered badly. If a key delivery is late, raise it at once rather than waiting.", "raise it at once rather than waiting", "Yossi Sheffi, The Resilient Enterprise (2005)"),
    ("Let people act locally", "Sheffi found that resilient firms share information widely and let people close to the problem make decisions. Tell your team what to do when stock fails to arrive, and trust them to substitute, re-merchandise or reorder.", "trust them to substitute, re-merchandise or reorder", "Yossi Sheffi, The Resilient Enterprise (2005)"),
]),
("2026-12-18", "lean-thinking", "Store Ops", "Cut the steps that add nothing", "James P. Womack and Daniel T. Jones", [
    ("Start from what customers value", "Womack and Jones say lean begins by defining value from the customer's point of view, not the organisation's. Before changing a routine, ask what the shopper actually gets from each step. If nobody would pay for it or notice it gone, question it.", "ask what the shopper actually gets from each step", "James P. Womack and Daniel T. Jones, Lean Thinking (1996)"),
    ("Map the whole journey", "The authors urge mapping every step a product goes through and removing the ones that create no value, which they call waste. Walk one delivery from the back door to the till and note every extra touch, wait and trip to the stockroom.", "note every extra touch, wait and trip to the stockroom", "James P. Womack and Daniel T. Jones, Lean Thinking (1996)"),
    ("Let demand pull stock", "Lean asks work to flow without stopping, and where it cannot, to be pulled by what the customer takes rather than pushed by a plan. Refill shelves based on what has sold, in small, frequent runs, instead of one big push at the start of the day.", "Refill shelves based on what has sold", "James P. Womack and Daniel T. Jones, Lean Thinking (1996)"),
]),
("2026-12-18", "what-is-strategy", "Strategy", "Choose what not to do", "Michael E. Porter", [
    ("Doing better isn't a strategy", "Porter separates operational effectiveness, doing the same things as rivals but better, from strategy, which means doing different things or doing them differently. Both matter, but better running alone is easy to copy. Know what makes your store different, not just efficient.", "Know what makes your store different, not just efficient", "Michael E. Porter, \"What Is Strategy?\", Harvard Business Review, 1996"),
    ("Strategy needs trade-offs", "Porter argues a real position means choosing what not to do, because some activities clash. A store cannot be cheapest, fastest and most luxurious at once. Be clear with the team which customers you serve best and which requests you will politely decline.", "which requests you will politely decline", "Michael E. Porter, \"What Is Strategy?\", Harvard Business Review, 1996"),
    ("Fit makes it hard to copy", "Porter's Southwest Airlines example shows advantage coming from many activities that reinforce each other; rivals who copied only a few parts failed. Check that your ranges, layout, staffing and service all point the same way.", "all point the same way", "Michael E. Porter, \"What Is Strategy?\", Harvard Business Review, 1996"),
]),
]
