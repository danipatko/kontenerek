# labrec: user guide

labrec records the commands that you type in a shell and the output of each command. The output is the text that your terminal shows, with stdout and stderr together. Later, you select the commands for your report and export them as Markdown.

## Requirements

- Linux or WSL2.
- Python 3.8 or later. labrec uses only the standard library.
- bash or zsh.
- The `base64` command from GNU coreutils.

## Install

1. Copy the file `tools/labrec/labrec` to the machine.
2. Make the file executable:

   ```sh
   chmod +x tools/labrec/labrec
   ```

3. Optional: add an alias to `~/.bashrc` or `~/.zshrc`:

   ```sh
   alias labrec=/path/to/tools/labrec/labrec
   ```

## Record commands

1. Start a recording session. Give the session a name:

   ```sh
   labrec start hpa
   ```

   labrec starts a new shell. The prompt starts with `[rec]`.
2. Type your commands as usual. labrec records each command, its output, its exit code, its directory and the time.
3. Type `exit` or push Ctrl-D to stop the recording.

To add more commands to the same session later, use the same session name again.

If you do not give a session name, labrec uses the session `default`. labrec uses the shell from `$SHELL`. To use a different shell, add `--shell bash` or `--shell zsh`.

## Select commands for the report

1. Show the recorded commands:

   ```sh
   labrec list hpa
   ```

2. Open the picker:

   ```sh
   labrec pick hpa
   ```

   The top half shows the commands. The bottom half shows the output of the current command.

3. Use these keys:

   | Key | Action |
   |---|---|
   | Up, Down (or k, j) | Move to the previous or next command. |
   | Space | Add the command to the report, or remove it. |
   | t | Type a title for the command. |
   | n | Type a note for the command. |
   | J, K | Move the command down or up in the report order. |
   | PgDn, PgUp | Scroll the output. |
   | e | Write the report to `report.md` in the current directory. |
   | q | Close the picker. |

   The number in brackets, for example `[ 2]`, is the position of the command in the report.

4. When you type a title or a note, push Enter with no text to keep the current value. Type `-` to delete the value.

labrec saves your selection immediately. When you open the picker again, your selection is still there. You can open the picker in a second terminal while the recording continues. Reopen the picker to see the new commands.

## Export to Markdown

- Write the selected commands to a file:

  ```sh
  labrec export hpa -o report.md
  ```

- Write the selected commands to the terminal:

  ```sh
  labrec export hpa
  ```

- Write all commands, selected or not:

  ```sh
  labrec export hpa --all -o all.md
  ```

Each command becomes one section. The section has a heading, the note, and a code block with the command and its output. If the exit code is not 0, the section shows the exit code.

## Where labrec keeps the data

labrec keeps the data in `~/.local/share/labrec`. To use a different directory, set the `LABREC_DIR` environment variable.

Each session has two plain-text files:

- `<session>.jsonl` contains one JSON line for each command. The output is raw, with color codes.
- `<session>.pick.json` contains your selection, titles and notes.

To delete a command from a session, delete its line in the `.jsonl` file with a text editor.

The recorded output can contain IP addresses, tokens or passwords. Examine the report before you publish it.

## Limits

- Full-screen programs (for example `less`, `vim`, `top`, `watch`, `k9s`) do not give usable text. labrec writes "full-screen program: output not recorded" for these commands. Use a command that prints lines, for example `kubectl get hpa -w` instead of `watch kubectl get hpa`.
- labrec removes colors from the exported output.
- If you type keys while a command runs, the terminal can show these keys in the output. labrec records them too.
- In bash, labrec takes the command text from the shell history. If your `.bashrc` shares history between terminals (`history -n` in `PROMPT_COMMAND`), the command text can be wrong.
- labrec sets `PAGER=cat` and `GIT_PAGER=cat` in the recorded shell, so that programs print their output and do not open a pager.
