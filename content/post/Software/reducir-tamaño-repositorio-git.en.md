---
title: Shrink the size of a git repository
description: How to measure what a git repository takes up, compact it, find the largest files in its history and remove them with git filter-repo
date: 2019-04-27
lastmod: 2026-12-17
slug: reducir-tamano-repositorio-git
image: "/covers/software.png"
tags:
  - git
categories:
  - Software
---

In this post we will see how to reduce what a git repository takes up. It is usually caused by
binaries, backups or generated files that were pushed at some point; even if they are deleted in
a later commit, they stay in the history and every clone downloads them.

## Measuring

```bash
git count-objects -vH
```

`size-pack` is what the compressed history takes up, which is what a `git clone` downloads.

## Compacting

```bash
git reflog expire --all --expire=now
git gc --prune=now --aggressive
```

- **reflog expire**: deletes the local record of where the branches have been, which keeps alive
  commits that are no longer on any branch.
- **gc --prune=now**: removes objects that are not reachable and recompresses the rest;
  `--aggressive` compresses more at the cost of taking quite a lot longer.

This only affects the local copy and cannot be undone: after `reflog expire` we will no longer be
able to recover with `git reflog` a commit lost to a `reset` or a `rebase`. If the repository is
still taking up a lot of space, the problem is in the history.

## Finding the largest files in the history

```bash
git rev-list --objects --all \
  | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' \
  | awk '$1 == "blob"' | sort -k3 -n -r | head -n 20
```

Shows the 20 largest files in any commit, with their size in bytes and their path, including
those that no longer exist on the current branch.

## Removing them from the history

[git filter-repo][filter-repo] rewrites the history, removing the files we tell it to. It is the
tool git's own documentation recommends instead of `git filter-branch`. It is installed with
`dnf install git-filter-repo`, `apt install git-filter-repo` or
`pip install git-filter-repo`, and for safety it only works on a freshly made clone:

```bash
git clone URL repo-limpio && cd repo-limpio

# A specific path (file or directory)
git filter-repo --path backups/ --invert-paths

# Or every file over 10 MB
git filter-repo --strip-blobs-bigger-than 10M
```

When it finishes, the hashes of all the affected commits change and `filter-repo` removes the
`origin` remote to avoid an accidental push, so it has to be added again and the push has to be
forced:

```bash
git remote add origin URL
git push --force --all
git push --force --tags
```

Before doing this, keep the following in mind:

- It is a destructive change for everyone who works with the repository: they have to clone it
  again, since a `pull` on top of the old history uploads the deleted files again.
- GitHub or GitLab protected branches reject `push --force` until the protection is disabled.
- If what is being removed is a secret (password, token, private key), rewriting the history
  **is not enough**: any earlier clone, fork or cache still has it, so it has to be revoked and a
  new one generated.

## Keeping it from growing again

- **.gitignore** for generated files, dependencies (`node_modules/`, `venv/`) and backups.
- **[Git LFS][lfs]** for binaries that do need to be versioned (images, models, ISOs): only a
  pointer is kept in the repository and the file goes to separate storage.
- If we only need the code and not the history, the clone can be much lighter:
  `git clone --depth 1 URL` only downloads the last commit, and
  `git clone --filter=blob:none URL` downloads old commits' files only when they are needed.

[filter-repo]: https://github.com/newren/git-filter-repo
[lfs]: https://git-lfs.com/
