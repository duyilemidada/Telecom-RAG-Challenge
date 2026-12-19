#Predict: if split_into_chunks ran on this file's words with size=60 and overlap=10, where would the cuts fall in the snippet you pasted? Would the heading ### 11.3.3 VAL UE configuration data stay with its first sentence? - so that 60 words in a chunk , gets previous 10 words if i is not 0, - no the words before are more than 60, you mean first chunk, everything will be scattered across cunks
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")

path_to_raw_md = r"C:\Users\USER\.cache\huggingface\hub\datasets--GSMA--3GPP\snapshots\a056f6018a7e8e67052aa68a702e272d0ae95d75\marked\Rel-19\23_series\23434\raw.md"

with open(path_to_raw_md, encoding="utf-8") as f:
    text = f.read()


def split_by_headings(text: str):
    lines = text.splitlines() # is every item in the list is a line in the full text

    section = [] # final box
    current_heading = ""
    current_lines = []
    for line in lines:
        if line.startswith("#"): # if its a heading 
            if current_heading or current_lines: # if we have heading or paragraphs 
                final_dict = {"heading": current_heading, "text": "\n".join(current_lines)}  
                section.append(final_dict) # we append heading and paragraphs


            current_heading = line # if the line is a heading we append that line as current heading
            current_lines = [] # if the line is a heading we clean previous lines so that we dont add paragraphs that do not belong, then another line if is an heading  if current heading and we now do after its been added , the append to section

        
            
        else:
            current_lines.append(line)# if not a heading we just get the paragraph as current lines 
    section.append({"heading": current_heading, "text": "\n".join(current_lines)})
    return section
      
sections = split_by_headings(text)

number_of_sections = len(sections) # so they are asking how many dicts is in the list if the number of sections?

text_length_list = []
for item in sections:
    text_length = len(item["text"].split())
    text_length_list.append(text_length)

sorted_length_list = sorted(text_length_list)

middle_index = len(sorted_length_list) // 2
median_words = sorted_length_list[middle_index]
print("median_words", median_words)

lines_fewer_than_20 = []
for item in sorted_length_list:
    if item < 20:
        lines_fewer_than_20.append(item)

number_of_lines_fewer_than_20 = len(lines_fewer_than_20)
print("numbers of lines fewer than 20", number_of_lines_fewer_than_20)
print("sections",len(sections))
pairs = []
for sec in sections :
  word_count = len(sec["text"].split())
  heading = sec["heading"]
  pairs.append((word_count, heading))

sorted_pairs = sorted(pairs)

shortest_word_count = sorted_pairs[:3]

longest_word_count = sorted_pairs[-3:] 
#print(shortest_word_count) # ao it will sort first by word count but since there are many zero word count it will use alphabetically , how many have 0 word count 
number_of_zero_word_count = []
list_of_zero_word_heading_with_void = []
for word_count ,  heading in pairs:
    if word_count == 0:
        number_of_zero_word_count.append((word_count, heading))
        if "void" in heading.lower():
            list_of_zero_word_heading_with_void.append(heading)
print("numer of zero_word heading with void:",len(list_of_zero_word_heading_with_void))
#print("number of zero word count",number_of_zero_word_count)
#print("longest word count",longest_word_count) # so this is a list containing tuple of three longest its a pair of word count and heading 

list_of_first_15_lines = []
for sec in sections:
    text = sec["text"]
    heading = sec["heading"]
    if "Contents" in heading or "Annex E" in heading:
       first_15_lines  = text.splitlines()[:15]
       list_of_first_15_lines.append(first_15_lines)

print(list_of_first_15_lines) 
#print("model max token", model.max_seq_length)
   
#Predict first: how many sections, what median length, and what fraction under 20 words? Then answer: what would you do with the very short ones, and what would you do with a section of 3,000 words? - so section is an  heading with paragraphs but above we are only just counting the text 90 sections,  median length - 1100 , less tha 20 words - less than 5 percent, we have to split over 3,000 into different cunks, smaller ones are too small for a cunk so merge 


def check_each_piece (word:str):
     pieces = word.split(".") #14.3.4A.1 for this it will be ["14", "3", "4A", "1"]
   
     for piece in pieces:
         if piece:
            base =  piece[:-1] if piece[-1].isalpha() else piece # so  if after removing the last alpha if piece still not a digit reject the entire word and return false which we will check downwards 
            if not base.isdigit():
                return False
     return True

def clause_number(heading_line:str):
   cleaned_heading =  heading_line.lstrip("# - *")
   heading_list =  cleaned_heading.split()
   if not heading_list:
       return None
   first_word = heading_list[0].strip("*")# removing any * attached on the other end

   result = check_each_piece(first_word)
  
   
   if  result :
       return first_word
   elif len(first_word) >= 3 and first_word[0].isalpha() and first_word[1] == "." and first_word[2].isdigit():
      return first_word
   elif  first_word == "Annex":
       if  len(heading_list) >= 2:
         return f"Annex {heading_list[1].strip(':')}"# the second word maybe C:  , so we are we stripping 
  
   else :
       return None

heading_list = []
for sec in sections:
    heading = sec["heading"]
    heading_list.append(heading)

for heading in heading_list:
    has_clause_number = clause_number(heading)
    if not has_clause_number :
        print(heading)


def parent_clause(value:str):
  result =  value.split(".")

  if len(result) <= 1: # so if there is less than or equal to 1 item in the list return nothing
     return None
 
  joined = ".".join(result[:-1]) # this slice removes the last
  return joined
print(parent_clause("11.4.6"))


def add_clause_info(sections):
    clause_field = None
    for sec in sections:
        heading = sec["heading"]
        result = clause_number(heading)
        if result :
            clause_field = result
        sec["clause"] = clause_field
         # so if heading does not have clause number , the section clause will inherit the previous clause number
    return sections

clause_to_heading = {}
for sec in sections:
   num = clause_number(sec["heading"])
   if num :
       clause_to_heading[num] = sec["heading"]

def breadcrumb(clause, clause_to_heading):
  current = clause
  chain = []
   

  while current is not None:
      if current in clause_to_heading : # if our parameter is truly a clause no
          chain.append(clause_to_heading[current])
      current = parent_clause(current) # slice last after . and check if its a clause number
  return chain[::-1]
        #append nothing if current is not a clause no     
print(breadcrumb("11.3.3", clause_to_heading))

# Each pair is (heading line, what clause_number SHOULD return).
tests = [
    ("## **3GPP**", None),
    ("## 5. Scope", None),
    ("## **3rd Generation Partnership Project; Technical Specification**", None),
    ("#### **6.5.3.6 Reference point HTTP-2 (between the HTTP proxy and the HTTP server)**", "6.5.3.6"),
    ("### 14.3.4A Multicast resource management for 5GS", "14.3.4A"),
    ("### 9.3.2.7a Void", "9.3.2.7a"),
    ("## C.1 General", "C.1"),
    ("# Annex C (normative): Protocol realizations of LWP", "Annex C"),
    ("# --- Annex A (informative): SEAL integration", "Annex A"),
    ("## Foreword", None),
    ("###### Preconditions", None),
    ("# Annex", None),
    ("### 11.3.3 VAL UE configuration data", "11.3.3"),
    ("#### 14.3.4A.1 General", "14.3.4A.1"),
    ("###### 14.3.4A.8.2.2.1 Service continuity from broadcast to unicast", "14.3.4A.8.2.2.1"),
]

for heading, expected in tests:
    got = clause_number(heading)
    status = "ok  " if got == expected else "FAIL"
    print(status, repr(heading[:40]), "expected", expected, "got", got)
