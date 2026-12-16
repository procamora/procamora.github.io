---
title: Git guide
description: Git is a version control system designed by Linus Torvalds with efficiency and reliability in mind, for keeping track of applications with a large number of source files.
date: 2016-02-19
lastmod: 2026-12-17
slug: git-guide
image: "/covers/software.png"
tags:
  - git
  - linux
  - windows
  - consola
  - programacion
  - ramas
  - repositorio
  - submodulo
categories:
  - Software
---

# Introduction

Git is a version control system designed by Linus Torvalds with efficiency and reliability in mind, for keeping track of applications with a large number of source files.

> **Note (2026):** this article is from 2016. Two changes since then are worth knowing: since git 2.28 the initial branch can be called `main` (`git config --global init.defaultBranch main`), which is GitHub's default, although I still use `master` here as in the original; and since git 2.23 there are `git switch` (change or create branches) and `git restore` (discard changes), which are clearer than `git checkout`, which did both.

## Good practices

Each developer or team can use Git however suits them. A common good practice, though, is to use four kinds of branches: Master, Development, Features and Hotfix.

- **Master**:
    The main branch. It holds what is deployed in production, so it must always be stable.

- **Development**:
    Branched from master. It is the integration branch: every new feature is merged into it. Once the integration is done and any bugs are fixed, that is, once the branch is stable, development can be merged into master.

- **Features**:
    Each new feature is built in its own branch, branched from development. When the feature is ready, the branch is merged into development, where it is integrated with the other features.

- **Hotfix**:
    Bugs found in production that must be fixed and released urgently. That is why these branches come from master. Once the bug is fixed, the branch is merged into master. Finally, so that it does not fall behind, master is merged into development.

The main commands are:

- [Basic operations](#header0):
- [Working with branches](#header1):
    - [Local branches](#mark4)
    - [Remote branches](#mark5)
- [Working with submodules](#header2):
- [Other options](#header3):



# Basic operations {#header0}

Once git is installed and ready, we can use the following commands.

## Initializing a repository in an existing directory

If we have a directory with code and want to turn it into a git repository:

```bash
$ git init
```

This creates a new subdirectory called .git with every file the repository needs, a skeleton of a Git repository. Nothing in your project is tracked yet.


## Adding files

To start tracking changes to a file, use `git add`:

```bash
$ git add <file_name>
```

If there are several files and we do not want to add them one by one, we can add them all at once:

```bash
$ git add .
```


## Committing changes

To commit the files we have staged:

```bash
$ git commit -m 'initial version of the project'
```

> The -m flag sets the commit message.


## Pushing changes to the server
Once the changes are committed to our local repository, `git push` sends them to the server:

```bash
$ git push origin master
```


## Cloning a repository

To get a local copy of a repository, use `git clone [url]`. There are several ways to clone:

- Clone a repository

    ```bash
    git clone git@github.com:procamora/Wiki-Pelican.git
    ```

- Clone a repository into a directory with a given name

    ```bash
    git clone git@github.com:procamora/Wiki-Pelican.git wiki
    ```

- Clone recursively, with submodules:
    ```bash
    git clone --recursive git@github.com:procamora/Wiki-Pelican.git
    ```

> You can clone a repository over SSH or HTTPS. With SSH you do not have to authenticate every time you push to the server.


## Repository status

Shows the current state of the branch, such as uncommitted changes.

If everything is clean, the output is:
```bash
$ git status
On branch master
nothing to commit, working directory clean
```

If there are pending changes:
```bash
$ git status
On branch master
Untracked files:  #<-- We have new files.
  (use "git add <file>..." to include in what will be committed)
   Archivo2.txt #<-- The new file git does not know about.
nothing added to commit but untracked files present (use "git add" to track)
```


## Comparing differences

To see the lines added and removed in a modified file:

```bash
git diff file
```

To see the changes you have staged for your next commit:

```bash
git diff --cached
```


## Removing files

To remove a file from Git, you have to remove it from the tracked files (more precisely, from the staging area) and then commit. `git rm` does that, and also deletes the file from your working directory so you do not see it as untracked.

If you just delete the file from your working directory, it shows up under "Changed but not updated" (that is, unstaged) in the `git status` output:

```bash
$ rm grit.gemspec
$ git status
# On branch master
#
# Changed but not updated:
#   (use "git add/rm <file>..." to update what will be committed)
#
#       deleted:    grit.gemspec
#
```

If you then run `git rm`, the removal is staged:

```bash
$ git rm grit.gemspec
rm 'grit.gemspec'
$ git status
# On branch master
#
# Changes to be committed:
#   (use "git reset HEAD <file>..." to unstage)
#
#       deleted:    grit.gemspec
#
```

The next time you commit, the file will be gone and no longer tracked. If you had already modified the file and staged it, you have to force the removal with `-f`.

## Moving files

Unlike many other version control systems, Git does not explicitly track file moves. If you rename a file, Git stores no metadata saying so. Git is smart enough to figure it out afterwards, though.

So it is a little confusing that Git has an mv command. To rename a file in Git you can run:

```bash
$ git mv README.txt README
```

Which is equivalent to:

```bash
$ mv README.txt README
$ git rm README.txt
$ git add README
```



## git log (several views)

After a few commits, or after cloning a repository with history, you will probably want to look back at what has changed. The most basic and powerful tool for that is `git log`.

With no arguments, git log lists the commits in reverse chronological order, newest first. Each commit is shown with its SHA-1 checksum, the author's name and email, the date and the commit message.

One of the most useful options is -p, which shows the changes introduced by each commit. You can also use -2 to show only the last two entries: `git log -p -2`.


git log also has summary options. For example, to see some statistics for each commit, use --stat: `git log --stat`.

## Amending the last commit

We often commit and then realise we forgot to stage a file, or changed something too late and want it in the previous commit. That is what this command is for.

Let's make some changes, commit them and then add another change.


```bash
$ touch README.md
$ echo '# Git repository for the Git from scratch course' >> README.md
$ git status # output omitted
$ git add README.md
$ git commit -m "Add README.md"

# Now we change and stage another file.

$ echo 'We add the third line' >> Archivo2_cambio_de_nombre.txt
$ git add Archivo2_cambio_de_nombre.txt

# Two options here: 1) keep the same message 2) change it

$ git commit --amend --no-edit # Keep the same message
$ git commit --amend -m "New message for the change"
```

> It is very important NOT to use this command if the commit has already been pushed to the remote server: it changes the commit hash and you will end up with a conflict that is hard to sort out.



## Unstaging a file

When we stage a file by mistake, or run `git add .` when we did not want to add every modified file, `git reset` takes one file or all of them out of the staging area.

This is how it works when we add every modified file and undo the add: `git reset HEAD`

```bash
$ git add .                 # stage every file

$ git status                # show the current state
On branch master
Your branch is up-to-date with 'origin/master'.
Changes to be committed:
  (use "git reset HEAD <file>..." to unstage)

        modified:   README.md
        new file:   prueba

$ git reset HEAD            # undo the add
Unstaged changes after reset:
M       README.md

$ git status                # show the current state
On branch master
Your branch is up-to-date with 'origin/master'.
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git checkout -- <file>..." to discard changes in working directory)

        modified:   README.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)

        prueba

no changes added to commit (use "git add" and/or "git commit -a")
```

And this is how it works when we add one file and undo the add of just that file: `git reset HEAD <file>`

```bash
$ git add prueba                # stage the file prueba

$ git status                    # show the current state
On branch master
Your branch is up-to-date with 'origin/master'.
Changes to be committed:
  (use "git reset HEAD <file>..." to unstage)

        new file:   prueba

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git checkout -- <file>..." to discard changes in working directory)

        modified:   README.md

$ git reset HEAD prueba             # undo the add for prueba
Unstaged changes after reset:
M       README.md

$ git status                       # show the current state
On branch master
Your branch is up-to-date with 'origin/master'.
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git checkout -- <file>..." to discard changes in working directory)

        modified:   README.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)

        prueba

no changes added to commit (use "git add" and/or "git commit -a")
```



## Discarding changes to a file

To throw away every change made to a file since the last commit, use `git checkout file` (or, since git 2.23, `git restore file`).


```bash
$ git status
On branch master
Your branch is up-to-date with 'origin/master'.
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git checkout -- <file>..." to discard changes in working directory)

        modified:   README.md

no changes added to commit (use "git add" and/or "git commit -a")
$ git checkout README.md

$ git status

On branch master
Your branch is up-to-date with 'origin/master'.
nothing to commit, working directory clean
```

## Showing your remotes

To see which remote repositories you have configured, run `git remote`. It lists the names of the remotes. If you cloned the repository, you should at least see *"origin"*, the default name Git gives to the server you cloned from:

```bash
$ git remote
origin
```

Add -v to see the URL of each remote:

```bash
$ git remote -v
origin  git@github.com:procamora/Wiki-Personal.git (fetch)
origin  git@github.com:procamora/Wiki-Personal.git (push)
```

## Adding remotes

To add a new remote with a short name to refer to it, run `git remote add [name] [url]`:

```bash
git remote add wiki https://github.com/procamora/Wiki-Personal.git
```


## Fetching from your remotes

To get data from a remote, use `git fetch [remote-name]`. You can usually leave the name out, since there is only one remote.

This fetches everything from the remote project that you do not have yet. Afterwards you have references to every branch on the remote, which you can merge or inspect at any time.

```bash
$ git fetch
```


## Pushing to your remotes

When your project is in a state you want to share, you push it to a remote with `git push [remote-name] [branch-name]`. To push your master branch to your origin server:

```bash
$ git push origin master
```

This only works if you cloned from a server you have write access to and nobody has pushed in the meantime. If you and someone else clone at the same time, they push and then you push, your push will be rejected. You will have to fetch their work and incorporate it into yours first.


## Fetching from your remotes and updating your files

This command is very similar to `git fetch`, but it does two things: `git pull` runs a `git fetch` followed by a `git merge`. It downloads the changes from the remote repository and merges them with your local changes.

Note: this command can lead to conflicts.


```bash
$ git pull
```



## git tag (several kinds)

Git has two main kinds of tags: lightweight and annotated. A lightweight tag is much like a branch that never moves: a pointer to a specific commit. Annotated tags, however, are stored as full objects in the Git database. They are checksummed; contain the tagger's name, email and date; have a tagging message; and can be signed and verified with GNU Privacy Guard (GPG). Annotated tags are generally recommended so you have all this information, but if you want a temporary tag and do not need the rest, lightweight tags are available too.

### Annotated tags

Creating an annotated tag is simple. The easiest way is to pass `-a` to the `tag` command.

`-m` sets the message, which is stored with the tag. If you do not give a message for an annotated tag, Git opens your editor so you can write one.

```bash
$ git tag -a v1.4 -m 'my version 1.4'
$ git tag
v0.1
v1.3
v1.4
```


You can see the tag data along with the tagged commit with git show:

```bash
$ git show v1.4
tag v1.4
Tagger: Scott Chacon <schacon@gee-mail.com>
Date:   Mon Feb 9 14:45:11 2009 -0800

my version 1.4
commit 15027957951b64cf874c3557a0f3547bd83b3ff6
Merge: 4a447f7... a6b4c97...
Author: Scott Chacon <schacon@gee-mail.com>
Date:   Sun Feb 8 19:02:46 2009 -0800

    Merge branch 'experiment'
```

This shows the tagger, the date the commit was tagged and the annotation message before the commit information.

Once you have created tags and want to share them with the remote, push with the --tags flag:

```bash
$ git push origin master --tags
Total 0 (delta 0), reused 0 (delta 0)
To git@github.com:procamora/Wiki-Personal.git
 * [new tag]         v1.4 -> v1.4
```


### Lightweight tags

Another way to tag commits is with a lightweight tag. This is basically the commit checksum stored in a file; nothing else is kept. To create a lightweight tag, leave out `-a`, `-s` and `-m`:

```bash
$ git tag v1.4-lw
$ git tag
v0.1
v1.3
v1.4
v1.4-lw
v1.5
```

This time, if you run git show on the tag, you see no extra information. The command just shows the commit.

```bash
$ git show v1.4-lw
commit 15027957951b64cf874c3557a0f3547bd83b3ff6
Merge: 4a447f7... a6b4c97...
Author: Scott Chacon <schacon@gee-mail.com>
Date:   Sun Feb 8 19:02:46 2009 -0800

    Merge branch 'experiment'
```

## Ignoring files

Files git should not track (compiled binaries, dependencies, files with secrets…) are listed in a `.gitignore` file at the root of the repository, one pattern per line:

```
*.log
build/
.env
```

If the file was already tracked, adding it to `.gitignore` is not enough: stop tracking it with `git rm --cached file`.


## Other useful commands

Update your remote references when another developer has deleted a remote branch:

```
$ git remote prune origin
```


Discard every uncommitted change (it cannot be recovered):

```
$ git reset --hard HEAD
```


Revert the commit identified by "commit_hash":

```
$ git revert <commit_hash>
```



# Working with branches {#header1}

A Git branch is simply a movable pointer to one of those commits. The default branch is master. The first commit creates the master branch pointing to it. With every commit, the branch moves forward automatically, so master always points to the latest commit.
What happens when you create a new branch? A new pointer is created that you can move freely.

As a good practice, changes to the project should be made in branches, and only after checking that they work as intended do we merge them into the main branch. That keeps the main branch as clean as possible.

## Local branches {#mark4}

The commands in this section are:

- git checkout -b
- git branch (several options)
- git merge
- git branch -d

### Creating a local branch

`checkout -b branch_name` is the shortcut to create a new branch from the current one and switch to it.

```bash
$ git checkout -b sbrk
# we created the new branch and switched to it
Switched to a new branch 'sbrk'
```

### Checking which branch you are on

`git branch` manages branches. It has many options; these are the ones I use most.

To see which branch you are on, run `git branch`. It lists every local branch, with an asterisk (*), in green, next to the current one.

```bash
$ git branch
* master
  sbrk
```

To see the last commit of each branch, use *-v*: `git branch -v`

```bash
$ git branch -v
* master       44dc25c Create init
  sbrk 44d6g5g add rama
```

List every local and remote branch:

```bash
$ git branch -a
* master
  sbrk
  remotes/origin/HEAD -> origin/master
  remotes/origin/master

```

`git branch -r` lists only the remote branches.


### Switching branches

To switch from one branch to another, use `git checkout branch_name` (or `git switch branch_name`):

```bash
$ git checkout master
D       content/code/2015_12_03_usos_rsync.md
M       theme/plumage
Switched to branch 'master'
```

### Merging branches

To merge two branches, use `git merge branch_name`. Be careful when merging, since conflicts are likely. A conflict happens when the same file has different changes to the same lines in each branch.

To merge:

1. Switch to the branch that should receive the work from the other branch.
2. Merge the other branch: `git merge other_branch`

For example, to bring the work done in *sbrk* into *master*:

```bash
$ git checkout master
$ git merge sbrk

# The merge went through cleanly, without conflicts.
Updating 0022f43..bc8fc31
Fast-forward
 README.md | 5 +++++
 1 file changed, 5 insertions(+)
```


### Deleting a local branch

To delete a branch, use `git branch -d branch_name` or `git branch -D branch_name`.

The difference matters: `-d` only deletes the branch if it has been merged, and fails otherwise; `-D` deletes it even if it has not been merged.

It is good practice to delete a branch after merging it into the main branch.

For example, to delete *sbrk* after merging it:

```bash
$ git branch -d sbrk
Deleted branch sbrk (was bc8fc31).
```

### Resolving conflicts

When merging two branches you will sometimes get conflicts, because the same lines were changed in different branches. When that happens, git stops the merge halfway and marks the problem in each conflicting file with the lines `<<<<<<<`, `=======` and `>>>>>>>`. Open the file, leave the code or text as it should be, remove those markers and then run `git add file`, `git commit` and push.

```bash
$ git checkout master
$ git merge sbrk

# A conflict happened
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```



## Remote branches {#mark5}

A remote branch is a reference to the state of a branch in a remote repository.

Remote branches are named `(remote)/(branch)`: the main branch of the remote is `origin/master`, and every other branch on the remote has the `origin` prefix followed by its name, for example `primera-rama`.

Important: unless you run `git push origin master` every time you want to back up your local changes to the main branch, the remote branch will fall behind.

### Creating a remote branch

To create a remote branch, first create a local branch with `git checkout -b branch` and then push it to the server with `git push origin branch`.

Local branches are not synced with remote branches automatically; you have to do it by hand.

Important: a local branch can be linked to a remote branch with a different name.

```bash
$ git checkout -b sbrk
Switched to a new branch 'sbrk'

# now we create it on the remote repository.

$ git push origin sbrk
Total 0 (delta 0), reused 0 (delta 0)
To git@github.com:codeheroco/tutorial-git.git
 * [new branch]      sbrk -> sbrk
```


### Deleting a remote branch

To delete a branch on the server, use `git push origin --delete branch_name`, or the older form `git push origin :branch_name`.

The older form tells the server to drop the branch: it is almost the same command used to create it, with a `:` before the branch name.

```bash
$ git push origin --delete sbrk
$ git push origin :sbrk      # equivalent
```


### Tracking a remote branch

Cloning a repository downloads every branch, but only creates a local branch for the main one (`master`); the rest stay as remote branches (`origin/...`). To work on one of them too, create its local branch with `git checkout --track origin/<branch_name>`, or the short form `git checkout -t origin/<branch_name>`. If a remote branch called `branch_name` exists, this creates a local branch `branch_name` that tracks the remote branch with the same name.

```bash
$ git checkout --track origin/sbrk
```


To work on a remote branch under another name, create a new local branch (nueva_rama) linked to the remote branch on the server (sbrk):

```bash
$ git checkout -b nueva_rama origin/sbrk
Branch nueva_rama set up to track remote branch sbrk from origin.
Switched to a new branch 'nueva_rama'
```


# Working with submodules {#header2}

A submodule is another git repository included in ours in a directory, pinned to a specific commit. To add one:

```bash
git submodule add git@github.com:procamora/procamora.github.io.git output
```

To clone a repository with submodules, use `git clone --recursive` or, if it is already cloned, fetch them with:

```bash
git submodule update --init --recursive
```

Source [1][submodulos]

[submodulos]: https://chrisjean.com/git-submodules-adding-using-removing-and-updating/


# Other options {#header3}

## Changing a remote's URL

`git remote set-url origin <URL>`



## Deleting a commit

`git reset --hard HEAD~1`

> This deletes the last commit and its changes. As with `--amend`, do not do it if you have already pushed it: use `git revert` instead.



## Showing configured remote URLs

`git remote -v`



## Duplicating a repository

```bash
# Make a bare clone of the repository
git clone --bare git@github.com:procamora/old-repository.git

# Mirror-push to the new repository
cd old-repository.git
git push --mirror git@github.com:procamora/new-repository.git

# Remove our temporary local repository
cd ..
rm -rf old-repository.git
```

Source [1][duplicar]

[duplicar]: https://docs.github.com/en/repositories/creating-and-managing-repositories/duplicating-a-repository


Sources: [Wikipedia][wikipedia], [Pro Git][progit], [codehero (Spanish)][codehero]



[wikipedia]: https://en.wikipedia.org/wiki/Git
[progit]: https://git-scm.com/book/en/v2
[codehero]: https://web.archive.org/web/20161214120224/http://codehero.co/series/git-desde-cero.html
