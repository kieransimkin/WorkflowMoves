# Recover a repository operation

## Establish the baseline

Record the exact repository, identity, command class, last confirmed remote state and error. Check the supported CLI authentication status without exposing secrets.

## Procedure

Separate transport errors, missing scopes, repository permissions and missing resources using a read-only request. Use documented sign-in with the intended account. Preserve branch protection and existing credentials.

## Verify and record

Read the exact remote ref, pull request or release before repeating a write. Verify the resulting SHA independently and report any capability hold.
