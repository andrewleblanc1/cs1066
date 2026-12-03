### Prompted OpenAI GPT-6 Luna on 20261202

See `classnotes/cn21.ipynb` for a brief description of the prompt.

## 1. Important threads and arcs in the course organization

### A. From problem definition to specification, implementation, and iteration
The course opens by making design and problem-solving—not code production—the center of the work. Students move from deciding what to build, to decomposing a problem, writing a specification, prompting for an implementation, and extending it in pieces. Later, they revisit specification as an iterative activity: exploring a design space, deciding what “good enough” means, and identifying when to stop.

**Why it matters:** This is a strong organizing idea for a course aimed at people who do not already program. It presents coding as one means of solving a problem, and gives students a repeatable process they can apply to unfamiliar tasks. It also supports outcomes around decomposition, prompting, and building real solutions.

### B. A gradual shift in how much authority students give AI
An important arc is the increasing scope of AI’s role:

- Initially, AI helps produce bounded pieces of code, such as fetching data for one company.
- Students then ask it to extend programs, build pipelines, and generate web apps.
- Later, AI makes more design decisions about an interface and, in the M&A exercises, turns underspecified goals into consequential rankings.
- The course then treats AI as part of the prototype itself: a test user, a game player, a RAG system, or an agent using tools.
- Near the end, students examine workflows involving multiple agents, tool calls, parallelism, and MCP.

There is a useful distinction within this arc: letting AI make a minor interface choice is not the same as letting it decide which employees to retain.

**Why it matters:** Students need to learn not just how to grant AI autonomy, but how the risks change with the kind of decision being delegated. This arc connects prompt quality and design control to judgment, oversight, and verification.

### C. Growing literacy in generated code and software concepts
The course introduces students to code structures and software-management practices in stages: functions and variables; modules and imports; JSON and dictionaries; lists, conditionals, and loops; objects and tests; then databases, schemas, and queries. In parallel, students practice reading code for gist, interpreting errors, and working in an environment with virtual environments, libraries, and git.

**Why it matters:** “I can ask AI to write code” is fragile if the student cannot tell what the code is doing or whether it is plausible. This thread supports the outcomes on understanding generated code, debugging, and working with different tools. The emphasis on recognizing enough to judge—not becoming a professional programmer—is appropriate to the course’s premise.

### D. From data acquisition to data quality, persistence, and retrieval
The data work grows in scope and structure:

1. Fetch EDGAR data and scrape a website.
2. Save data and make plots.
3. Use APIs, URLs, JSON, authentication, and API keys.
4. Work with larger datasets, dataframes, cleaning, combining sources, missing values, and outliers.
5. Use relational databases and SQL, including attention to provenance.
6. Build a knowledge base and use keyword, semantic, and hybrid retrieval in RAG.

**Why it matters:** This gives students a useful conceptual progression from “get some data” toward “manage and retrieve information responsibly.” The shift from dataframes to databases to RAG also helps distinguish what belongs in a database, what an LLM contributes, and where a system’s information comes from.

### E. From generating a program to testing and verifying it
The course does not stop at “ask the AI to test what you built.” It develops a more deliberate approach through error interpretation, recognizing an appropriate fix, unit and regression tests, test coverage, equivalence classes, edge and exceptional cases, and testing an implementation to uncover its assumptions. Later data and ranking work reinforces the need to inspect whether AI translated a request into sensible numbers and expressions.

**Why it matters:** This is one of the course’s most important threads. AI-generated software can appear to work while doing the wrong thing. A student who can devise checks, inspect outputs, and distinguish a plausible fix from a risky one is less likely to be stuck—or to trust a result simply because it runs.

### F. From AI as assistant to AI as a system component
The course changes the role of AI over time. At first, the student converses with an AI to learn, get feedback, or generate code. Later, the prototype may include an AI user or player. Then students study RAG, reasoning models, tool use, agentic loops, multi-agent systems, concurrency, and MCP.

**Why it matters:** This exposes students to a different kind of design problem: they are no longer only using AI to build an application; they are deciding how an application should use AI. That is a valuable conceptual expansion, particularly when paired with attention to context windows, rate limits, tool behavior, and error handling.

### G. Increasing attention to constraints and operational choices
Several topics ask students to consider tradeoffs beyond the prompt itself: which tool is appropriate, how much freedom an AI coding assistant should have on a computer, when to start a new chat, how to manage context, whether parallel work is safe, how to limit use of expensive models, and how a local app differs from a public one.

**Why it matters:** These are practical forms of AI literacy. The syllabus outcome about choosing tools and recognizing limits is not just theoretical; it appears in questions about costs, permissions, model selection, and deployment.

### H. From local prototypes to sharing work
The course begins in coding environments and eventually covers hosting, front-end and back-end structure, public access, and access control. Peer play, peer critique, prompt comparison, and mentor feedback also provide recurring opportunities to see how other people interpret a problem and a solution.

**Why it matters:** A prototype is more useful when someone besides its creator can understand and use it. This arc supports the sharing outcome and gives students feedback that may reveal design assumptions they would miss on their own.

---

## 2. Where the scaffolding benefits learners, and why

- **The early emphasis on design and decomposition gives beginners a way to start.** “One piece at a time,” a good specification, and the distinction between specification and implementation help make a large task manageable before students have much coding knowledge.

- **The EDGAR work appears to offer a useful vertical slice.** Starting with data for one company, then extending the work toward plotting and a web app, can show how a small working piece grows into a larger prototype. It also creates a recurring problem students can revisit rather than treating every topic as disconnected.

- **The course makes reading and judgment part of AI-assisted work.** Reading code for gist, comparing outputs from the same prompt, and asking whether the AI’s implementation makes sense build habits that are especially important for novices.

- **Several concepts are introduced close to the problems that motivate them.** JSON and API keys accompany API work; testing concepts accompany a broken game; data-cleaning concepts accompany roster data; databases and provenance accompany a decision-support problem. This can help technical vocabulary feel purposeful rather than abstract.

- **The course offers multiple modes of learning with AI.** Students practice using it as a tutor, a code generator, a source of feedback, and a component in an application. That variety supports more flexible and realistic use than teaching “prompting” as a single technique.

- **The repeated use of peer comparison is valuable.** Comparing prompts, playing a peer’s cleaned-up game, and getting critique can demonstrate that different reasonable specifications lead to different solutions. That reinforces the course’s point that design choices matter.

- **Testing and debugging receive substantial attention.** The move from error messages to fixes, then to unit tests, regression tests, edge cases, and verification of consequential calculations is a strong answer to the risk that students may otherwise treat generated code as a black box.

- **The move from dataframes to databases to RAG has a sound conceptual shape.** Students encounter increasingly structured approaches to storing and retrieving information, while also learning that an LLM and a database are not interchangeable.

- **The course explicitly asks students to consider stopping conditions and rollback.** Deciding when a tool is good enough, recognizing dead ends, and backing out unhelpful complexity are realistic skills for iterative work—not just technical details.

- **The final move to hosting gives sharing a concrete endpoint.** It helps connect local prototypes to the practical questions that arise when another person uses an app.

---

## 3. Where the scaffolding and/or organization could be improved, and why

- **The first coding task may arrive before enough coding and environment confidence has been built.** Students begin with an EDGAR data problem and must also set up a coding environment. The course then introduces basic code structures in the next session. For beginners, tackling an unfamiliar problem, a new toolchain, and generated code at once could create unnecessary cognitive load. A tiny, low-stakes “hello world” or data-transformation exercise before the EDGAR task could separate setup friction from problem-solving.

- **The web-scraping problem is explicitly described as a poor fit for AI, but its role in the sequence could be clearer.** It can be a useful example of a task that should not be delegated in that way. But if students encounter it before they have a strong model of APIs or the limits of LLMs, they may experience it mainly as a frustrating failure. It would help to state the learning purpose upfront and provide a more suitable alternative path, such as an API-based version.

- **Code concepts sometimes seem to follow the tasks that may require them.** Functions, imports, lists, conditionals, and loops appear across several sessions, including after students have already built or extended programs. Just-in-time teaching can be effective, but beginners may need a clearer map of which concepts they are expected to recognize and which they can safely ask AI to handle. A recurring “what you should be able to read now” guide could help.

- **Testing and verification could be introduced earlier, even if the formal treatment comes later.** Students work on generated programs before the dedicated testing unit. Early lightweight habits—define an expected result, check a small sample, compare against a known answer—would make verification part of the workflow from the beginning. The later unit could then deepen those habits with formal tests and coverage.

- **The course’s increase in AI autonomy could more explicitly distinguish low-stakes from consequential decisions.** The transition from letting AI choose a “pleasant-looking” UI to asking it to rank employees is pedagogically potent, but it also raises very different issues. The latter could benefit from an explicit decision framework: what is a recommendation versus a decision, what evidence is being used, how assumptions are surfaced, and where human review is required.

- **The M&A employee-retention scenario deserves a particularly careful frame.** It is a strong way to teach how underspecified instructions can produce hidden assumptions and questionable rankings. But without explicit guardrails, students may read the exercise as demonstrating a legitimate way to automate employment decisions. The course should clearly label the exercise’s limits and make bias, fairness, and human accountability part of the analysis—even if a full treatment of those subjects is deferred.

- **Some advanced topics arrive in a dense late sequence.** RAG, reasoning models, agentic loops, multi-agent systems, concurrency, MCP, multimodality, and hosting are substantial subjects. A short overview of each can provide useful exposure, but it may leave learners with many new terms and little time to apply them. A clearer distinction between “core skill to practice” and “important concept to recognize” would help students understand what mastery is expected.

- **The progression from agents and tool use to parallelism could use a concrete bridge.** Agentic loops and tool calls are followed by execution order, data dependencies, and concurrency patterns. These are related, but students may not see why one motivates the other unless they trace an actual workflow, identify dependencies, and then compare sequential and parallel versions.

- **The course’s treatment of costs and operational risk could start earlier.** The course itself notes that costs should be considered from day one, but credit use, environmental impact, and limiting expensive-model work are prominent later. A small recurring “cost, privacy, and permissions” check on early exercises could make this principle operational rather than retrospective.

- **Public hosting arrives after security has been explicitly listed as outside the course.** The course does introduce access control and logins, which is useful, but public deployment can expose students to risks beyond access control. It would help to distinguish a safe classroom deployment from a production service, and to include a simple pre-publication checklist: sensitive data, API-key handling, permissions, data retention, and who can access the app. This is especially important because students are told not to distribute prototypes at scale, yet they do learn to make a web app public.

- **Tool evaluation could be made more explicit and systematic.** The course discusses different coding agents and model differences, and advises students to avoid lock-in. A small comparison exercise using the same task, criteria, and verification process across tools could better support the outcome of choosing the right AI tool—without encouraging students to overfocus on changing model rankings.

- **The course could make the relationship between outcomes and assignments more visible.** Many outcomes appear to be addressed, but a simple map showing which problems provide practice in prompting, code reading, testing, sharing, and tool choice would help learners see their progress and help the instructor identify any outcome that receives only brief exposure.

---

## 4. Other comments

The course has a coherent underlying story: **start with a real problem; specify and decompose it; use AI to build a prototype; read and test what it produces; then gradually widen the system’s data, design decisions, and AI capabilities.** That is a strong structure for learners who do not intend to become professional programmers.

The most important thread to preserve is the connection between **AI delegation and human judgment**. The course is strongest when it asks students not only “Can AI build this?” but also “What did it assume?”, “How would I know if it worked?”, and “What happens if I let it decide more?” The M&A and exoplanet problems, testing work, provenance, and data-cleaning topics all have potential to reinforce that connection.

The main risk is breadth. The course covers a notably large range, from Python basics through databases, RAG, agents, concurrency, MCP, multimodal systems, and public hosting. That breadth can be a strength if the intended result is orientation and confidence exploring new tools. If students are expected to retain and independently apply all of it, the later topics may need more practice time or a clearer separation between core competencies and exposure to what comes next.
