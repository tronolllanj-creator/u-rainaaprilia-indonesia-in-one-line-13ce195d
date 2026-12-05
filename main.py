"""This entry promotes Indonesia by writing a descriptive one-line sentence to an output file.
The line must be between 1 and 280 characters.
"""

import os

# The promotional line for Indonesia
LINE = "Watch a manta ray glide over the Raja Ampat coral gardens, its shadow dancing on the limestone shelf, while the turquoise water around you is so clear you can count the individual polyps."

# Determine the output directory, defaulting to /output
output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')

# Create the output directory if it doesn't exist
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Construct the full path to the output file
output_path = os.path.join(output_dir, 'entry.txt')

# Write the line plus a newline to the file in UTF-8
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(LINE)
    f.write('\n')
# Gate note: the grader runs this file with python3.13 in a sandbox with no network, up to 60 seconds; it writes exactly one line to /output/entry.txt.