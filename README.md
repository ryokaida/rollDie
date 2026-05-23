# Roll DnD Dice in the Teriminal
This is a small Python program that enables you to roll dice in your terminal.

# Supported Platform
- Linux

# Set Up Instructions
1. Download/clone this repository to your laptop
2. Open your .bashrc file in your terminal.
3. Add an alias such as that will point to the *rollDie.py file* and accept up to 3 command line arguments.
```
alias roll='python path/to/the/repo/rollDie/rollDie.py $1 $2 $2'
```
4. You are now able to use your new alias to roll DnD dice in your terminal.  If you want to see more details about your rolls, please enable debug logging by adding `debug` to your command line arguments.

## Example Alias Calls
- `roll 1d20 +3`
- `roll 2d4 -1`
- `roll 3d6`
- `roll 3d4 debug`
- `roll 1d6 +10 debug`
