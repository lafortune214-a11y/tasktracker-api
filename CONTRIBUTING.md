# Contributing to TaskTracker API

## Workflow (GitHub Flow)
1. Pick the top card in Ready, assign yourself, move it to In progress.
   WIP limits: In progress 2 (one per person), Review 2.
2. Branch from an up-to-date main, named type/short-name, for example
   feat/delete-task, fix/empty-title, docs/api-table, chore/release.
3. Commit with Conventional Commits: type(scope): summary
   Types: feat, fix, docs, test, refactor, style, chore, ci, build.
   Reference the story in the body, for example: Refs #1
4. Push, open a pull request with the template, write "Closes #<n>",
   request your partner as reviewer, move the card to Review.
5. The reviewer answers within the session. The author addresses every
   comment, then merges with "Create a merge commit" and deletes the
   branch. Never push to main directly.

## Definition of Done

A task is considered complete only when all the following criteria are satisfied:

- [ ] All acceptance criteria are implemented and verified.
- [ ] The application runs without errors.
- [ ] All automated tests pass successfully.
- [ ] New features include appropriate test coverage.
- [ ] Code follows the project's formatting and naming conventions.
- [ ] API endpoints return the correct HTTP status codes.
- [ ] Documentation is updated when features change.
- [ ] Changes are reviewed before merging.
