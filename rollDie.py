import random
import sys
import logging


def rollDie(in_IntMax):
    """
    Generate a random number from 1 to the provided maximum number.

    Args:
        in_IntMax (int): The maximum number in the range for the random number generation

    Returns:
        The generated random number
    """
    return random.randint(1,in_IntMax)


def main():
    """
    Main: Roll DnD dice and add modifiers.

    Args:
        sys.argv: the die/dice to roll and the modifier to add - formatted like "1d20 +2", "1d20 -2", "2d4 2", 3d6", etc.; comes from command line arguments
        sys.argv[1]: The die/dice to roll - formatted like "1d20", "3d6", etc.; split on "d" to get its parts
        sys.argv[2]: The modifier to add - formatted like "+2", "-2", "2"; can be null/empty
        sys.argv[3]: The log level to use - "debug" or empty
    """
    # If "debug" is found in the command line arguments, set the log level to DEBUG.
    # Otherwise, set the log level to INFO.
    # Set the logging level - from https://www.geeksforgeeks.org/python/logging-in-python/
    if ("debug" in sys.argv):
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    # Retrieve the die/dice to roll from the command line arguments
    # Split on "d" - the first part is the number of dice to roll, the second number is the type of die (d20, d4, etc.)
    intNumDice = int(sys.argv[1].split("d")[0]) # Retrieve the number of dice to roll
    intDieType = int(sys.argv[1].split("d")[1]) # Retrieve the die type
    logging.debug("numDie: " + str(intNumDice))
    logging.debug("dieType: " + str(intDieType))

    # If there is less than 3 command line arguments or if the 2nd command line argument is "debug", then set the modifier to 0
    # otherwise, set it to the value from the command line argument.
    if ((len(sys.argv) < 3) or (sys.argv[2] == "debug")):
        intModifier = 0
    else:
        intModifier = int(sys.argv[2])
    logging.debug("modifier " + str(intModifier))

    # Initialize total
    intTotal = 0

    # Roll all the dice and add the results up
    for x in range(1,(intNumDice + 1)): # Ensure that the last die is included in the range
        intResult = rollDie(intDieType);
        logging.debug("Result of die#" + str(x) + ": " + str(intResult))
        intTotal = intTotal + intResult;
    logging.info("Final die result: " + str(intTotal))

    # Record if the result was a nat 20 or a nat 1 if rolling 1d20
    if (sys.argv[1] == "1d20"):
        if (intTotal == 20 or intTotal == 19):
            logging.info("nat 20")
        elif (intTotal == 1):
            logging.info("nat 1")

    # Add the modifier and print the final total
    intTotal = intTotal + intModifier
    logging.info("Final Total: " + str(intTotal))


if __name__ == "__main__":
    main();