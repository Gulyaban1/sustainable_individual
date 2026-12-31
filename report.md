# My view on clean code: *Easy to understand, maintain, and further develop*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Shengyun Sherif*
- **Email:** *shengyun_bilgin.sherif0034@stud.hkr.se*
- **Education program:** *TBSE3 Software Development*
- **Group in Assignment 2:** *the group, and a link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

In my opinion, clean code means that another developer can carry on the development from where I left off.

I strongly believe that giving variables, functions and classes clean names is the beginning. Then comes the structure of the functions and methods, where they should be created in a way to perform a single, clear task without contradictions and with minimal complexity.

I was lucky enough to learn about deterministic algorithms and pure functions, and since then I always think about segmenting my code into small, focused parts to reduce the complexity, improve readability and keep the code predictable.

<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->

## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

### What I did

I used the following tools and concepts for the first time. None of them seem overly complex, but I'm only beginning.

- **`uv`**: Adapting to coding with a project manager is not an easy transition; I need more time to take advantage of it.

- **`poe`**: It is very efficient to see the complexity with a single command: `uv run poe metrics`. I believe it will be the tool that I use most during this course, and possibly after.

- **`ruff`**: I didn't use it directly yet, since the files were already formatted. I will provide more insight after more practice.

- **`pytest`**: Running all tests together with `uv run pytest tests/dice -v` is convenient. When I had a failing test, it immediately displayed the name and line of the failing test, together with the error type `AssertionError`.

<!-- ADD OUTPUT FROM TERMINAL -->

- **`coverage`**: Useful tool to generate a coverage report. In addition to terminal output, it can also provide an HTML report to inspect test coverage, which would be convenient to share or present to others.

<!-- I CAN USE THE SAME REPORT FROM THE PRACTICE.MD -->

- **`mermaid`**: Straightforward diagramming syntax. I was already familiar with flowcharts and UML diagrams, and I actually love to have a visual representation of the program I'm working on.

### An open question

### What I think now

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did

- I learned about "arrange", "act" and "assert"

- I played the game in the Python interpreter and took notes while playing. I noticed that reaching to the goal was not enough to win the game, because the program was checking if the player score was above the target score.

<!-- ADD OUTPUT FROM PYTHON INTERPRETER -->

- I learned to set-up fixtures to test the program, which provides the same parameters to tests every time.

- I wrote tests.

- I created a `FakeDie` class, so the tests can use predictable, known values for the dice.

- I run several test cases together with `parametrize`. It is convinent to pass several parameters and have tests for different cases.

- I understand that full test coverage does not mean flawless code. All the program logic must be extensively tested to eliminate bugs.


### An open question

Raising `ValueError`s and `RuntimeError`s, and terminating a game after a wrong input was something I didn't encounter before. I don't know if this actually makes the code easier to test, but I definately need to look at it.

### What I think now

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did

<!-- BULLETS FOR NOW -->

- In this exercise I compared writing code and writing test first approach.

- After a few examples, writing tests (test-driven development) started to make sense.

- While working on failing tests, I convinced myself that writing failing tests steer coding in a safe way.

- Making a failing test green, without breaking the working parts of the program and other tests, forced me to write code in small blocks and think about future usability (Also reusabilitiy?).

- But when compared to the code-first approach, test-driven development is (or at least I am) considerably slower.

- When everything was working and all the tests were green, refactoring the code and improving the general structure were considerably easy.

- Additionally, I saw the benefits of ruff and now using the uv commands more regularly to check for tests, and see the metrics. My general understanding about the development tools improved.

- None of the steps in this exercise were unnecessarily long or complicated.

<!-- EVIDENCE WILL BE ADDED -->

### An open question

- After this exercise, if I had a verbally described task to perform, would I still be writing the tests first?

- Is it possible to have a coverage which is less than 100% in test-driven development?

### What I think now

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

- The code in [`src/pig_cli/play.py`](src/pig_cli/play.py) was difficult to test because input and output were mixed directly into the game logic. Seam 3 was hardest to work through because in addition to input/output, it also used global variables to track of the score, which took more time to untangle. (Commit: `1472565`)

- This exercise showed me the value of characterisation tests: pinning down what a program actually does is essential before changing it's structure. `monkeypatch` was especially useful here because it let me simulate `input`, `random.randint` and `time.sleep` without touching the program.

- Once the characterisation tests were green, I felt confident enough to open seams (`say`, `ask`, `roll`, `pause`) and write plain unit tests with stand-ins (`answers`, `dice`). Now I can delete most of the characterisation tests for rolling, holding and scoring because the unit tests are simpler, cover more, and are easier to extend. I would only keep a minimal check on `main()` and the default `roll_die()`, since unit tests alone reached 89%.

<!-- ADD EVIDENCE FROM COVERAGE -->
<!-- uv run pytest tests/pig_cli/test_play.py --cov=pig_cli.play --cov-report=term-missing -->
<!-- uv run poe coverage, from terminal -->

### An open question

 - Even though this project was relatively small, characterisation tests took a long time to write and I wonder how complicated could it be to write characterisation tests for a larger project.

 - Does %100 coverage in characterisation tests mean all the behavior tested, and how will I understand that the tests I wrote is good enough to start refactoring?

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
