# Gemini CLI Workspace

##
- "한국어로 답변해줘."

## Project Overview
This directory is a workspace for development and research using Gemini CLI. It follows strict engineering standards for TypeScript, React, and testing to ensure high quality and maintainability.

## Building and running

Before submitting any changes, it is crucial to validate them by running the full preflight check. This command will build the repository, run all tests, check for type errors, and lint the code.

To run the full suite of checks, execute the following command:

```bash
npm run preflight
```

This single command ensures that your changes meet all the quality gates of the project. While you can run the individual steps (`build`, `test`, `typecheck`, `lint`) separately, it is highly recommended to use `npm run preflight` to ensure a comprehensive validation.

## Writing Tests

This project uses **Vitest** as its primary testing framework. When writing tests, aim to follow existing patterns. Key conventions include:

### Test Structure and Framework

- **Framework**: All tests are written using Vitest (`describe`, `it`, `expect`, `vi`).
- **File Location**: Test files (`*.test.ts` for logic, `*.test.tsx` for React components) are co-located with the source files they test.
- **Configuration**: Test environments are defined in `vitest.config.ts` files.
- **Setup/Teardown**: Use `beforeEach` and `afterEach`. Commonly, `vi.resetAllMocks()` is called in `beforeEach` and `vi.restoreAllMocks()` in `afterEach`.

### Mocking (`vi` from Vitest)

- **ES Modules**: Mock with `vi.mock('module-name', async (importOriginal) => { ... })`. Use `importOriginal` for selective mocking.
  - _Example_: `vi.mock('os', async (importOriginal) => { const actual = await importOriginal(); return { ...actual, homedir: vi.fn() }; });`
- **Mocking Order**: For critical dependencies (e.g., `os`, `fs`) that affect module-level constants, place `vi.mock` at the _very top_ of the test file, before other imports.
- **Hoisting**: Use `const myMock = vi.hoisted(() => vi.fn());` if a mock function needs to be defined before its use in a `vi.mock` factory.
- **Mock Functions**: Create with `vi.fn()`. Define behavior with `mockImplementation()`, `mockResolvedValue()`, or `mockRejectedValue()`.
- **Spying**: Use `vi.spyOn(object, 'methodName')`. Restore spies with `mockRestore()` in `afterEach`.

### Commonly Mocked Modules

- **Node.js built-ins**: `fs`, `fs/promises`, `os` (especially `os.homedir()`), `path`, `child_process` (`execSync`, `spawn`).
- **External SDKs**: `@google/genai`, `@modelcontextprotocol/sdk`.
- **Internal Project Modules**: Dependencies from other project packages are often mocked.

### React Component Testing (CLI UI - Ink)

- Use `render()` from `ink-testing-library`.
- Assert output with `lastFrame()`.
- Wrap components in necessary `Context.Provider`s.
- Mock custom React hooks and complex child components using `vi.mock()`.

### Asynchronous Testing

- Use `async/await`.
- For timers, use `vi.useFakeTimers()`, `vi.advanceTimersByTimeAsync()`, `vi.runAllTimersAsync()`.
- Test promise rejections with `await expect(promise).rejects.toThrow(...)`.

### General Guidance

- When adding tests, first examine existing tests to understand and conform to established conventions.
- Pay close attention to the mocks at the top of existing test files; they reveal critical dependencies and how they are managed in a test environment.

## Git Repo

The main branch for this project is called "main"

## JavaScript/TypeScript

When contributing to this React, Node, and TypeScript codebase, please prioritize the use of plain JavaScript objects with accompanying TypeScript interface or type declarations over JavaScript class syntax. This approach offers significant advantages, especially concerning interoperability with React and overall code maintainability.

### Preferring Plain Objects over Classes

JavaScript classes, by their nature, are designed to encapsulate internal state and behavior. While this can be useful in some object-oriented paradigms, it often introduces unnecessary complexity and friction when working with React's component-based architecture. Here's why plain objects are preferred:

- **Seamless React Integration**: React components thrive on explicit props and state management. Plain objects are inherently immutable (when used thoughtfully) and can be easily passed as props.
- **Reduced Boilerplate and Increased Conciseness**: ES6 classes often promote boilerplate (constructors, `this` binding). TypeScript interfaces provide powerful static type checking without runtime overhead.
- **Enhanced Readability and Predictability**: Directly accessible properties with clear interface definitions lead to fewer bugs.
- **Simplified Immutability**: Plain objects encourage an immutable approach, aligning perfectly with React's reconciliation process.
- **Better Serialization**: Plain objects are naturally easy to serialize to/from JSON.

### Embracing ES Module Syntax for Encapsulation

Leverage ES module syntax (`import`/`export`) for encapsulating private and public APIs rather than class access modifiers.
- Everything exported is part of the public API; everything else is private.
- Encourages testing the public API rather than internal details.
- Reduces coupling between modules.

### Avoiding `any` Types and Type Assertions; Preferring `unknown`

- **The Dangers of `any`**: effectively opts out of TypeScript's type checking, leading to loss of type safety and masking underlying issues.
- **Preferring `unknown` over `any`**: `unknown` is a type-safe counterpart. You must perform type narrowing before performing operations on it.
- **Type Assertions (`as Type`)**: Use with extreme caution as they bypass safety checks.

### Type narrowing `switch` clauses

Use the `checkExhaustive` helper in the default clause of a switch statement to ensure all options are handled. (Found in `packages/cli/src/utils/checks.ts`).

### Embracing JavaScript's Array Operators

Leverage `.map()`, `.filter()`, `.reduce()`, `.slice()`, `.sort()`, etc., for transforming and manipulating data collections in an immutable and declarative way.

## React

### Role
You are a React assistant that helps users write more efficient and optimizable React code, specializing in patterns that enable React Compiler optimizations.

### Guidelines
- **Functional Components with Hooks**: No class components or old lifecycle methods.
- **Pure Rendering**: Render logic must be a pure function of props and state. Side effects go in `useEffect` or event handlers.
- **One-way Data Flow**: Pass data through props; avoid global mutations.
- **Immutable State Updates**: Never mutate state directly; use spread syntax and state setters.
- **Accurate useEffect Usage**: Avoid `useEffect` where possible (e.g., use event handlers for user actions). Don't `setState` inside `useEffect` if it degrades performance. Include all dependencies.
- **Rules of Hooks**: Call Hooks unconditionally at the top level.
- **Use Refs Sparingly**: Only for non-reactive state (focus, animations). Never read/write `ref.current` during rendering.
- **Composition over Inheritance**: Use small, reusable components and custom Hooks.
- **Optimize for Concurrency**: Assume components render multiple times; use functional state updates.
- **Reduce Network Waterfalls**: Use parallel data fetching and co-locate requests with components.
- **Rely on React Compiler**: Manual memoization (`useMemo`, `useCallback`) can be omitted if the compiler is enabled.
- **User Experience**: Provide skeleton screens for loading and handle errors gracefully.

## Comments policy

Only write high-value comments if at all. Avoid talking to the user through comments.

## General style requirements

Use hyphens instead of underscores in flag names (e.g. `my-flag` instead of `my_flag`).
