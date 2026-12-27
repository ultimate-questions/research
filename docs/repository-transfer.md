# Moving the research repository

The intended destination is `ultimate-questions/research`. A transfer and a visibility change are separate actions. The public community website and organization profile have their own repositories. Keep both in place.

## Before the transfer

- Record the current main commit, branch tips, tags, open pull requests and collaborator roles. Save a private mirror. Coordinate with contributors who have work in progress. Repeat the release review for any later changes.
- Review the full history for personal data, including Git author and committer addresses. Check old branches, pull requests, comments, workflow logs, downloadable artifacts and rights to third-party material. Confirm contributors understand what will become public. A mailmap changes display names and leaves the original commit data accessible.
- Resolve the owner's licensing decision in [the existing task](../tasks/t-choose-license.md). Document exceptions for third-party content. Public visibility by itself grants no general licence to reuse the work.
- Review organization base permissions, Actions policy, branch rules and the connector's access. Restrict write access to designated contributors. Check that the validation workflow can run safely on external contributions. Require review for changes to automation, validation and research rules.
- Prepare the dashboard receiver to accept the destination workflow identity. Keep the numeric repository ID, signed digest, exact workflow path, push event and main branch checks. Update the community site's public data URL with a fallback before removing the old Pages source.

## Transfer and publication

1. Use [GitHub's transfer procedure](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository). Transfer the original repository to the organization. Leave the destination name free until the transfer, and rename to `research` if necessary. Keep the repository private during the move.
2. Compare repository ID, refs, access and pending work with the recorded state. Update remotes and integrations. Recheck organization permissions before changing visibility. GitHub Free for organizations requires a public repository for Pages.
3. When cleared for release, change visibility to public in the destination repository. Confirm that GitHub Actions is the Pages source. Never serve the research branch root. Only the generated index and revision marker belong in the Pages artifact.
4. Run the dashboard workflow on main for Pages. Check the deploy step and the new project URL at `https://ultimate-questions.github.io/research/`. Pages URLs do not follow repository redirects. Check the signed Sites upload on the next push to main. Compare both revision markers with the build SHA.
5. Check links from the organization homepage, contributor list and session history. Verify a fork can propose work without deployment access. Retire stale references only after both deployments and the history checks pass.

If the transfer stalls, keep the original repository intact and avoid creating a second copy at the destination. If private material is discovered after publication, restrict access promptly, rotate any exposed credentials and notify affected contributors. Returning a repository to private cannot recall copies already made.
