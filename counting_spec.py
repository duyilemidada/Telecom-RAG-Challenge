# Read the whole spec into ONE string. encoding="utf-8" matters on Windows,
# whose default encoding can choke on special characters in standards text.
path_to_raw_md = r"C:\Users\USER\.cache\huggingface\hub\datasets--GSMA--3GPP\snapshots\a056f6018a7e8e67052aa68a702e272d0ae95d75\marked\Rel-19\23_series\23434\raw.md"

with open(path_to_raw_md, encoding="utf-8") as f:
    text = f.read()

lines = text.splitlines()      # a list with one entry per line
print(len(text))               # characters
print(len(text.split()))       # words (split on any whitespace)
print(len(lines))              # lines

headings = []
for line in lines:
  if line.startswith("#"):
     headings.append(line)

number_of_heading = len(headings)