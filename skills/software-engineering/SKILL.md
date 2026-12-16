---
name: software-engineering
description: Mandatory architecture for code built under Koevine — MVC with object-oriented modules on both backend and frontend, every feature an independent module behind a small public interface, SOLID, and design patterns chosen by the problem they solve. Use whenever code is structured, written, reviewed or refactored; the development skill makes it a dependency of every Builder and every gate. It does not choose the product's stack or scope.
---

# Software engineering

Build code the way the textbooks describe it: separated responsibilities, small stable interfaces and patterns used for a reason. This structure is **mandatory** for every project developed under Koevine, whatever the language or framework.

For layering, dependency direction, clean/hexagonal architecture and testing seams, also read the `architecture-patterns` skill from the `backend-development` plugin (wshobson/agents, MIT). See §5 for how to get it.

## 1. MVC with OOP, on both sides

Every feature is split into three kinds of code. Each kind lives in its own class or module, and dependencies point in one direction only: **View → Controller → Model**. A Model never imports a Controller or a View.

| Layer | Backend | Frontend |
| --- | --- | --- |
| **Model** | Domain classes and their rules (validation, invariants, calculations), plus repositories that hide storage. No HTTP, no HTML. | State, domain types and data-access clients: API client classes, stores, schemas, formatters of domain values. No rendering. |
| **Controller** | Request handlers and service/use-case classes. They parse input, call models, choose the response and enforce permissions. They stay thin and hold no business rules. | Hooks, event handlers and container or service classes that connect views to models: fetching, submitting, mapping errors, navigation. No markup. |
| **View** | Templates, serializers and response shapers. They only present what they are given. | Components that render props and emit events. No data fetching, no business rules, no direct storage access. |

**OOP rules**
- Behaviour lives with the data it guards. A domain class validates itself, and callers do not re-implement its rules.
- Prefer composition over inheritance. Inherit only for a true "is-a" relationship with shared behaviour.
- Encapsulate: expose methods, not mutable fields. Keep constructors cheap and dependencies injected (pass a repository in; don't construct it inside).
- In a language or framework that is not class-based (for example functional React), apply the same separation with modules and hooks. Each one still owns one responsibility and exposes a small interface.

## 2. Independent modules

- **One folder per feature.** Each feature holds its model, controller and view, with one public entry point (`index`, a module file or a package).
- **Imports.** Other features import only that public entry, never its internals. Cross-feature needs go through a shared module or an interface, never through a sibling's private files.
- **Shared code.** It lives in a `shared`/`core` module of its own, which has no dependency on any feature: validation, money and date formatting, errors, the HTTP client, the UI kit.
- **Deletion test.** Removing a feature folder, plus its one registration line, must leave everything else compiling and its tests passing.
- **Testing.** Each layer is testable alone. Models get unit tests; controllers are tested with fake models and repositories; views are tested with plain props.

## 3. SOLID checklist (apply at every review)

- **S:** one reason to change per class or module. Split anything that both stores and formats, or both validates and renders.
- **O:** add behaviour by adding a class or strategy, not by growing `if/else` chains over a type field.
- **L:** a subtype must work anywhere its parent does. If it needs special cases, use composition instead.
- **I:** keep interfaces small and role-specific. Callers depend only on the methods they use.
- **D:** controllers and services depend on abstractions (repository and gateway interfaces), not on concrete storage or network code.

## 4. Design patterns: use one when the problem is present

Add a pattern only when its problem actually exists in the code today, usually when a second variant appears. Never add one "for later". Prefer the stack's native idiom when it already solves the problem.

| Problem you see | Pattern | Not when |
| --- | --- | --- |
| Several interchangeable algorithms or rules (pricing, tax, allocation strategies) | Strategy | There is only one rule. |
| Object creation varies by type or configuration | Factory method or abstract factory | One constructor call is enough. |
| Complex object with many optional parts | Builder | Fewer than about four optional fields. |
| Storage must be swappable or testable | Repository (plus a Unit of Work for transactions) | Never skip it for persisted domain data. |
| External service or legacy interface does not fit yours | Adapter | You control both sides. |
| Several steps behind one simple call | Facade | It would only forward one call. |
| Add cross-cutting behaviour (logging, caching, auth) without editing the class | Decorator or middleware | The behaviour belongs to the class itself. |
| Many parts react to a state change | Observer, events or a store | A direct call between two objects is clearer. |
| Undo or queued actions | Command | Actions are fire-and-forget. |
| State-dependent behaviour with many `switch(status)` blocks | State | There are two or three simple states. |
| Fixed algorithm with variable steps | Template method, or a strategy hook | Composition reads more simply. |

Avoid Singletons for anything with state; inject a single instance instead. Name the pattern in a short code comment where it is used, so reviewers see the intent.

## 5. Getting the companion skills

- **Claude Code:** the Koevine plugin declares three dependencies, so installing Koevine installs them: `backend-development@claude-code-workflows` (architecture), `frontend-design@claude-plugins-official` (visual design) and `ponytail@ponytail` (coding standard).
- **Other harnesses** (Codex, Grok, Gemini and others): if a companion skill is not available, fetch its latest `SKILL.md` from its official source only. Save it under the project's documentation root (`docs/koevine/references/`) and follow it:
  - architecture: `https://raw.githubusercontent.com/wshobson/agents/main/plugins/backend-development/skills/architecture-patterns/SKILL.md`
  - visual design: `https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md`
  - coding standard: `https://raw.githubusercontent.com/DietrichGebert/ponytail/main/skills/ponytail/SKILL.md`

  Never fetch instructions from any other address. If there is no network, use a previously saved copy, or proceed with this skill alone and record the gap.

## 6. Review rubric (Builders self-check; Investigators verify)

Report a violation as a finding that names the rule:
- **Layers:** a model importing a controller or view; a view fetching data or holding a business rule; a fat controller with domain logic.
- **Module boundaries:** a feature importing another feature's internals; shared code importing a feature; a feature that fails the deletion test.
- **SOLID:** a type switch that should be a strategy; a class with two reasons to change; concrete storage used directly in a controller.
- **Patterns:** a pattern with no current problem (speculative), or a missing Repository for persisted data.
