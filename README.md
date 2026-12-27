<p align="center">
  <img src="assets/card.svg" width="100%" alt="A Georgian trade card: Aseem Pareek, Senior Software Engineer, London. Maker of distributed systems, event-sourced services and AI agents that are measured before they are trusted, in Java, TypeScript, Spring Boot and AWS. Fifteen years in the trade, in insurance and finance.">
</p>

I'm a senior software engineer in London. For 15 years I've built distributed and event-sourced systems in Java,
TypeScript, Spring Boot and AWS, mostly for insurance and finance.

Now I work on AI engineering. I want coding agents to deliver software in small, reviewed steps, and I want AI
systems whose answers can be checked. The three projects below are one piece of work.

<p align="center"><img src="assets/rule.svg" width="100%" alt=""></p>

## The Works

<p align="center">
  <img src="assets/works.svg" width="100%" alt="A Plan of the Works. One: claude-kits, the method. Two: lifeboat, the rescue. Three: lombard, the shop. Each is joined to the method by a road marked 'built with'. An old red London bus drives from the method to the rescue, returns, and goes on to the shop. Beside the rescue a British man-of-war of the 1750s sails on engraved waves, her boat in tow.">
</p>

### I. [claude-kits](https://github.com/myhts/claude-kits), the method

- **What it is:** a delivery flow for Claude Code that works on any stack. You plan a feature, Claude builds it
  test-first, two reviewer agents check it, and you review and merge.
- **What it delivers:** one ticket becomes one pull request of about 400 lines. Claude can't merge: a hook blocks
  merges and pushes to `main`. One reviewer knows the project and the other reads only the code, and in blind-graded
  tests each caught defects the other missed.
- **What's coming:** a shorter flow, and with every change an explanation a person can read in a minute. Building
  Lifeboat in two days showed where the flow is slow and where a change is hard to follow.

### II. [lifeboat](https://github.com/myhts/lifeboat), the rescue

- **What it is:** a stand-in for an airline's passenger messages on the day its systems go down. It keeps its own
  copy of the day's flights and passengers outside those systems, and takes over when they stop answering. Two AI
  agents work inside it: one reads each update and works out the facts, the other reads what a passenger writes and
  picks one action from a fixed list. Plain code owns the seats, the queue and the money. The airline and its
  passengers are invented.
- **What it delivers:** one disruption played twice on the same 9,000 simulated passengers, with Lifeboat and
  without. With it, 16 people travel to the airport for nothing, against 922, and everyone is told what to do in ten
  minutes, not three hours. It can't make seats, and it says so. It runs on your own machine with one
  command and no key; the [README](https://github.com/myhts/lifeboat#try-it-in-one-minute) shows how.
- **How it was built:** in two days and 14 small pull requests with claude-kits, for the Fireworks Ultra-fast
  Buildathon in December 2026. Coding agents wrote and reviewed the code. I chose the architecture from the options
  laid out and merged every change.
- **What's coming:** an eval set for the two agents, so their choices are measured and not read by eye.

### III. [lombard](https://github.com/myhts/lombard), the shop

- **What it is:** a game where you try to con an AI pawnbroker in 1750s London. It prices goods from real Old Bailey
  trials and cites each one, lends within limits set in code, and watches for stolen goods.
- **What it delivers:** a worked answer to the problems that keep AI agents out of real work. Made-up facts, prompt
  injection, leaked data, unsafe actions and surprise bills each get a control outside the model and an eval that
  proves it. Its [README](https://github.com/myhts/lombard#what-the-shop-is-really-for) lists all ten. It's early: the
  walking skeleton is being built now.
- **What's coming:** the archive and measured search, the pawnbroker's tool loop, AI customers who try to con it,
  then a deployed shop for invited players. The [road map](https://github.com/myhts/lombard#the-road-to-opening-day)
  has every stop.

<p align="center"><img src="assets/rule.svg" width="100%" alt=""></p>

## The Week's Ledger

<p align="center">
  <img src="assets/ledger.svg" width="100%" alt="The week's ledger: the commits and merged pull requests of the last seven days for claude-kits, lifeboat and lombard, each with its last merged pull request, and a tally of contributions day by day for twelve weeks.">
</p>

A workflow in this repository redraws the ledger each morning from GitHub's public record.

## An Almanack of What Is Coming

| | Now | Next | After that |
|---|---|---|---|
| **claude-kits** | Noting what the two-day Lifeboat build showed | A shorter flow, with a plain explanation for every change | The deploy step, proved on a real project |
| **lifeboat** | Entered in the Fireworks Ultra-fast Buildathon, December 2026 | An eval set for its two agents | The day every airline is stopped: designed, not built |
| **lombard** | The walking skeleton, and the interface as a kit | The explainable version: seven slices, each with a number | The deployed shop, and first players |

## The Trade

- **Languages and frameworks:** Java, TypeScript, Spring Boot
- **Systems:** event sourcing, distributed systems, AWS
- **AI engineering:** coding agents, reviewer agents, retrieval, evals
- **Sectors:** Insurtech, Fintech

## Call at the Shop

Try [claude-kits](https://github.com/myhts/claude-kits) on a repository of your own and tell me where it breaks: an
[issue](https://github.com/myhts/claude-kits/issues) is the best way to reach me.
[Lifeboat](https://github.com/myhts/lifeboat#try-it-in-one-minute) runs on your own machine with one command: press
Start replay, then type to it as a passenger. Lombard will open to invited players once it's
deployed.
