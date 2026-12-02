#! /usr/bin/env python3

""" wrapclipboard.py """

import sys
import pyperclip
from titlecase import titlecase
import re
import textwrap

# default wrap length
WRAP = 40

# -------------------------------------------------------------------
def main():
    """ Main function. """
    clipboard = False
    argv = sys.argv[1:]

    if not argv or argv[0] == '':
        # try clipboard
        inputtext = pyperclip.paste()
        if inputtext != "".strip():
            clipboard = True
        else:
            # no arguments, no clipboard text
            sys.exit(1)
    else:
        inputtext = ' '.join(argv)
        inputtext = inputtext.strip()
    

    inputtext = re.sub(r"\s+", " ", inputtext)
    inputtext = re.sub(r" +", " ", inputtext)

    wrapper = textwrap.TextWrapper(width = WRAP) 
    
    wraplist = wrapper.wrap(text = inputtext)
    outputtext = ""
    for line in wraplist:
        outputtext += line + "\n"
    outputtext = outputtext.strip()

    if clipboard:
        pyperclip.copy(outputtext)

    print(outputtext, file=sys.stdout)


# ------------------------------------------------------------
if __name__ == '__main__':
    main()
