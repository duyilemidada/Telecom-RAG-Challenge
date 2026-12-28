from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
import re
from lesson_10 import  retrieve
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


def check_each_piece (word:str):
     pieces = word.split(".") #14.3.4A.1 for this it will be ["14", "3", "4A", "1"]
   
     for piece in pieces:
        if piece:
            base =  piece[:-1] if piece[-1].isalpha() else piece # so  if after removing the last alpha if piece still not a digit reject the entire word and return false which we will check downwards 
            if not base.isdigit():
                return False
        else :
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

def parent_clause(value:str):
  result =  value.split(".")

  if len(result) <= 1: # so if there is less than or equal to 1 item in the list return nothing
     return None
 
  joined = ".".join(result[:-1]) # this slice removes the last
  return joined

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

def breadcrumb(clause, clause_to_heading):
  current = clause
  chain = []
   

  while current is not None:
      if current in clause_to_heading : # if our parameter is truly a clause no
          chain.append(clause_to_heading[current])
      current = parent_clause(current) # slice last after . and check if its a clause number
  return chain[::-1]
        #append nothing if current is not a clause no 

def blocks(text:str):
  clean_lines = []
  result = text.splitlines()
  for line in result:
    clean_line = line.strip()
    clean_lines.append(clean_line)
  clean_text = "\n".join(clean_lines)
  raw_blocks = clean_text.split("\n\n") # so split by spaces between like two paragraphs, so above split each paragraph into one item in the list
  clean_block_list = [] 
  for block in raw_blocks:
    clean_block = block.strip()
    if clean_block:  
      clean_block_list.append(clean_block)
  return clean_block_list
def word_size(text):
    return len(text.split())

def token_size(text):
    return len(model.tokenizer.encode(text))

def pack_texts(units, budget, sep="\n\n", size_fn=word_size):
    current_words = 0 # so for a unit if unit size and current_word is greater than budget and unit(s) already exist in side current group , join items in current group with line breaks , append that to groups , empty current group so that we can add units in next iteration , set current words to zero, so for next if like unit size is 30 , current words is zero and budget is 100 it does to else we increase current words by unit size , append unit to current group 
    current_group = []
    groups = []
    for unit in units:
        unit_size = size_fn(unit) # so size_fn gives number of words in unit 
        
        unit_size_plus_current_words_sum  = unit_size + current_words
        if current_group and unit_size_plus_current_words_sum > budget:
            result = sep.join(current_group)
            groups.append(result)
            current_group = []
            current_words = 0
        current_words = current_words + unit_size
        current_group.append(unit)
    if current_group:
        result = sep.join(current_group)
        groups.append(result)
   
    return groups

#block = "\n".join(["line one has five words"] * 3)       # 15 words, 3 lines print(split_big_block(block, 100) == [block]) - so five words per line , three lines thats 15 words in all the lines so going through the entire logic does not make sense we can just check if its below budget  and return the block  immediately 

#big = "\n".join(["w w w w w"] * 10)                       # 50 words in 10 lines print([len(c.split()) for c in split_big_block(big, 20)]) - here 5 words on a line , 10 lines , we split each line into item in a list use in packs text, from pack text each chunk will contain 4 lines 5 words per line times 4 line = budget , print(split_big_block(big, 20)[0].count("\n")) - in the first chunk get number of lines ,  3 blank lines , so current group contains words on a line with this lines joined by  two blank  lines , so we spe we are using just one 



def split_big_block(block: str, budget,sep="\n", size_fn=word_size):
    block_length =  size_fn(block) # get number of words in block 
    if block_length <= budget:
        return  [block]
    block_pieces =  block.splitlines()
    groups = pack_texts(block_pieces, budget, sep, size_fn)
    return groups


sections_to_drop = [
    "Annex E"
]
def is_boilerplate(sec):
    if sec["clause"] is None:
      return True
    for heading in sections_to_drop:
        if heading.lower() in sec["heading"].lower():
            return True 
            # we are dropping around 15 sections
    return False

#  block_length =  size_fn(block) # get number of words in block  or text for pack tests , we minus  breadcrumb length - budget 200 so for like 10 thats 190 tokens, we pass that 190 budget to split big block which split if block is greater than 190 tokens, it now uses token check on the block , if its more than 190 tokens we split , its never going to be over 256 because the budget is under and its from budget breadcrumb is coming from  
def clean_line(line):
   line_cleaned_dash = re.sub(r"-{3,}", "---", line) # here im replacing any dash thats 3 or more to exactly three
   cleaned_line =  re.sub(r" {2,}", " ", line_cleaned_dash)
   # here im replacing any space thats 2 or more to exactly 1
   return cleaned_line
def clean_text(text):
      cleaned_list = []
      line_list =  text.split("\n")
      for line in line_list:
            cleaned_list.append(clean_line(line) )
      cleaned_section_text = "\n".join(cleaned_list)
      return cleaned_section_text
def make_chunks(sections, clause_to_heading, budget=200):
    chunks = []
   
    for sec in sections:
        
        sec_text = sec["text"]
        cleaned_section_text = clean_text(sec_text)
        units = []
        if is_boilerplate(sec):
            continue            # "continue" skips to the next section in the loop
        # 1. blocks(sec["text"])  -> list of blocks
        chain =  breadcrumb(sec["clause"], clause_to_heading) # so will check if clause is in a heading and will give us the chain 
        cleaned_chain = []
        for item in chain :
          cleaned_chain.append(item.strip("# *")) 
        cleaned_heading = sec["heading"].strip("# *")
        if not cleaned_chain or cleaned_chain[-1]  != cleaned_heading:
            cleaned_chain.append(cleaned_heading)
        breadcrumb_chains =  " > ".join(cleaned_chain)
        breadcrumb_chains_token_length =  token_size(breadcrumb_chains) 
        prefix_token_length = token_size("TS 23.434")
        breadcrumb_plus_prefix = breadcrumb_chains_token_length + prefix_token_length
        text_budget = max(30, budget - breadcrumb_plus_prefix)
        #lets say 7 words- 150 = 143 , so 143 word count in text field, and it must not be more than 30 words for breadcrumb
        list_of_blocks =  blocks(cleaned_section_text)
        groups_of_blocks = []
        for block in list_of_blocks:
          
          
          groups_of_blocks =  split_big_block(block, text_budget, sep="\n", size_fn=token_size)
         
          units.extend(groups_of_blocks)# since im going to get a list from split big block if its one or many items looping is not going to be wrong and the logic is correct?
        
        pieces = pack_texts(units, text_budget,  sep="\n\n", size_fn=token_size)
        clause = sec["clause"]

        for piece in pieces :
           chunks.append({"clause": clause, "breadcrumb": breadcrumb_chains, "text": piece}) 
            
        # 2. for each block: if over budget, split_big_block(...), else keep it whole.
        #    Collect everything into one flat list called `units`.
        # 3. pieces = pack_texts(units, budget)
        # 4. for each piece, append a dict to `chunks` with:
        #    "clause", "breadcrumb" (the heading chain joined with " > "), "text"

      # 9 chunks , around 1400 words per sec["text"]
      
    return chunks


def hit_at_k(questions, k):
    for question in questions:
       top_indices =  retrieve(question, k)