#Predict: if split_into_chunks ran on this file's words with size=60 and overlap=10, where would the cuts fall in the snippet you pasted? Would the heading ### 11.3.3 VAL UE configuration data stay with its first sentence? - so that 60 words in a chunk , gets previous 10 words if i is not 0, - no the words before are more than 60, you mean first chunk, everything will be scattered across cunks
import statistics
import time
import json
import re
import numpy as np
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
import tiktoken
from spec_tools import split_by_headings, check_each_piece, clause_number, parent_clause, add_clause_info, breadcrumb, blocks, pack_texts, split_big_block, is_boilerplate, make_chunks
from questions import labelled, test_style
enc = tiktoken.get_encoding("cl100k_base")   # the tokenizer the organisers use for scoring



path_to_raw_md = r"C:\Users\USER\.cache\huggingface\hub\datasets--GSMA--3GPP\snapshots\a056f6018a7e8e67052aa68a702e272d0ae95d75\marked\Rel-19\23_series\23434\raw.md"

with open(path_to_raw_md, encoding="utf-8") as f:
    text = f.read()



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
#print("numbers of lines fewer than 20", number_of_lines_fewer_than_20)
#print("sections",len(sections))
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
#print("numer of zero_word heading with void:",len(list_of_zero_word_heading_with_void))
#print("number of zero word count",number_of_zero_word_count)
#print("longest word count",longest_word_count) # so this is a list containing tuple of three longest its a pair of word count and heading 

list_of_first_15_lines = []
for sec in sections:
    text = sec["text"]
    heading = sec["heading"]
    if "Contents" in heading or "Annex E" in heading:
       first_15_lines  = text.splitlines()[:15]
       list_of_first_15_lines.append(first_15_lines)

#print(list_of_first_15_lines) 
#print("model max token", model.max_seq_length)
   
#Predict first: how many sections, what median length, and what fraction under 20 words? Then answer: what would you do with the very short ones, and what would you do with a section of 3,000 words? - so section is an  heading with paragraphs but above we are only just counting the text 90 sections,  median length - 1100 , less tha 20 words - less than 5 percent, we have to split over 3,000 into different cunks, smaller ones are too small for a cunk so merge 





heading_list = []
for sec in sections:
    heading = sec["heading"]
    heading_list.append(heading)

for heading in heading_list:
    has_clause_number = clause_number(heading)
    if not has_clause_number :
        print(heading)



#print(parent_clause("11.4.6"))




clause_to_heading = {}
for sec in sections:
   num = clause_number(sec["heading"])
   if num :
       clause_to_heading[num] = sec["heading"]

    
#print(breadcrumb("11.3.3", clause_to_heading))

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
   # print(status, repr(heading[:40]), "expected", expected, "got", got)




def check_heading(sections, clause_no):
  for sec in sections:
    heading_clause_no =  clause_number(sec["heading"])
    if clause_no == heading_clause_no :
        return sec["text"]
section_text = check_heading(sections, "9.3.11.2")
clean_block_list = blocks(section_text)

number_of_blocks = len(clean_block_list)
#print(number_of_blocks)
for block in clean_block_list:
    number_of_words =  len(block.split())
    #print(number_of_words)



def pack_sizes(sizes, budget):
   current_group = []
   groups = []
   for size in sizes:
         
        total_in_group = sum(current_group)
        total_of_size_plus_group = total_in_group + size
        if current_group  and total_of_size_plus_group > budget:
              groups.append(current_group)
              current_group = []
        
        current_group.append(size)
   if current_group:
        groups.append(current_group)
   return groups

pack_tests = [
    (([40, 70, 30, 90, 20], 100), [[40], [70, 30], [90], [20]]),
    (([300, 20], 100),            [[300], [20]]),
    (([], 100),                   []),
]
for (sizes, budget), expected in pack_tests:
    got = pack_sizes(sizes, budget)
    print("ok  " if got == expected else "FAIL", sizes, "->", got)



for item in labelled:
  section_text = check_heading(sections, item["gold"]) 
  if section_text :
    first_150_char = section_text[:150]
    print(item["gold"], repr(first_150_char))
  else :
      print(item["gold"], "-> MISSING OR EMPTY CONTAINER!")

passages_with_five = [
    "The AMF handles registration and mobility management for the user equipment.",   # index 0
    "The SMF manages PDU sessions and allocates IP addresses to the user equipment.", # index 1
    "Handover moves a phone from one cell to another cell while the user is moving.", # index 2
    "The UPF forwards user data packets between the radio network and the internet.", # index 3
    "Charging records are generated by the CHF for every data session.",              # index 4
]
passages_with_two = [
    "The AMF handles registration and mobility management for the user equipment.",   # index 0
    "The SMF manages PDU sessions and allocates IP addresses to the user equipment.", # index 1
]
passage_one = [
    "The AMF handles registration and mobility management for the user equipment.",   # index 0 
]
passage_zero = []


q_one = "How is caller device  transfered between towers when dialer is in transit"


def build_prompt(question, options, retrieved_passages):
   numbered_passge_list = []
   option_list = []
   for index,  passage in enumerate(retrieved_passages, start=1):
      numbered_passage = f"[{index}] {passage}"
      numbered_passge_list.append(numbered_passage)
   passge_on_its_own_line = "\n".join(numbered_passge_list)
   if options:
     for key,  text in options.items():
        option_string = f"{key}. {text}"
        option_list.append(option_string)

     option_on_its_own_line = "\n".join(option_list)
     return f"You are a telecom standards assistant. Answer using ONLY the context below.\nContext:\n{passge_on_its_own_line}\nQuestion: {question} \n Options: \n{option_on_its_own_line}\nReply with only the letter of the correct option."
   else :
      return f"You are a telecom standards assistant. Answer using ONLY the context below.\nContext:\n{passge_on_its_own_line}\nQuestion: {question}\nReply with only TRUE or FALSE."

options = {}
prompt_with_five_p = build_prompt(q_one, options, passages_with_five )
prompt_with_two_p = build_prompt(q_one, options, passages_with_two )
prompt_with_one_p = build_prompt(q_one, options, passage_one )
prompt_with_zero_p = build_prompt(q_one, options, passage_zero )

def count_words(text:str):
    return len(text.split())

def count_tokens(text):
    return len(enc.encode(text))

#print("token count of passages with five passage",count_tokens(prompt_with_five_p))
#print("token count of passages with two passage",count_tokens(prompt_with_two_p)) # for this i predict 19 token , 26 words
#print("token count of passages with one passage",count_tokens(prompt_with_one_p))
#print("token count of passages with zero passage",count_tokens(prompt_with_zero_p))

#print("word count of passages with five passage",count_words(prompt_with_five_p))
#print("word count of passages with two passage",count_words(prompt_with_two_p))
#print("word count of passages with one passage",count_words(prompt_with_one_p))
#print("word count of passages with zero passage",count_words(prompt_with_zero_p))


Annex_E_text  = check_heading(sections, "Annex E")
if Annex_E_text:
   
    first_15_lines_of_Annex_E_list = Annex_E_text.splitlines()[:15]
    first_15_lines_of_Annex_E = "\n".join(first_15_lines_of_Annex_E_list)
    print("number of token for 15 lines from Annex 5 raw ",count_tokens(first_15_lines_of_Annex_E))
    clean_first_15_lines_of_Annex_E_list = []
    for line in first_15_lines_of_Annex_E_list:
       cleaned_line =  " ".join(line.split()) # so for like "i   love  flying " = ["i", "love", "flying"] = "i love flying" - we are  removing spaces 
       clean_first_15_lines_of_Annex_E_list.append(cleaned_line)
    cleaned_first_15_line_text = "\n".join(clean_first_15_lines_of_Annex_E_list)
   # print("number of token for 15 lines from Annex 5 cleaned ",count_tokens(cleaned_first_15_line_text))

sections_to_drop = [
    "Annex E"
]
sections = add_clause_info(sections)



sections_without_boilerplate = []
number_sections_dropped = 0

sections_dropped = []
for sec in sections:
   result =  is_boilerplate(sec)
   if result:
      number_sections_dropped= number_sections_dropped + 1
      sections_dropped.append(sec["heading"])
   else :
       sections_without_boilerplate.append(sec)

#print(number_sections_dropped)
#print(sections_dropped)


block = "\n".join(["line one has five words"] * 3)       # 15 words, 3 lines
#print(split_big_block(block, 100) == [block])             # expected True

big = "\n".join(["w w w w w"] * 10)                       # 50 words in 10 lines
#print([len(c.split()) for c in split_big_block(big, 20)]) # expected [20, 20, 10]
#print(split_big_block(big, 20)[0].count("\n"))            # expected 3 (4 lines, joined by single newlines)





for question in labelled:
    clause = question["gold"]

    sec_text = check_heading(sections ,clause )
    print(clause)
    if sec_text: 
      print(repr(sec_text[:150]))
for question in test_style:
    clause = question["gold"]

    sec_text = check_heading(sections ,clause )
    print(clause)
    if sec_text: 
      print(repr(sec_text[:150]))

chunks = make_chunks(sections, clause_to_heading)
print("number of chunks", len(chunks))
# 1500 chunks , none over budget

number_of_chunks_over_budget = 0
chunks_over_budget = []
word_count_list = []
index_text_list = []
for chunk in chunks:
    index_text = f"TS 23.434 {chunk['breadcrumb']}\n\n{chunk['text']}"
    index_text_list.append(index_text)
    word_count_in_index_text = len(index_text.split())
    word_count_list.append(word_count_in_index_text)
    chunk_token_count = len(model.tokenizer.encode(index_text))
    
    if chunk_token_count > 256:
        number_of_chunks_over_budget = number_of_chunks_over_budget + 1
        chunks_over_budget.append((chunk_token_count, chunk))
words_under_30 = []
for word_count in word_count_list:
   if word_count < 30:
      words_under_30.append(word_count) 
print("fraction chunks under 30", len(words_under_30) / len(chunks))
print("max words",max(word_count_list))
print("median words",statistics.median(word_count_list))
print("min words",min(word_count_list))

top_chunk_over_budget = sorted(chunks_over_budget, key=lambda pair: pair[0], reverse=True)[:3] # this will now use the count to sort right 

for count , chunk in top_chunk_over_budget:
  print("token over budget chunk text",count, chunk["text"])
print(number_of_chunks_over_budget)

def check_if_present(snippet, chunks ) :
   for chunk in chunks:
      if snippet in chunk["text"]:
          return True
      
for question in test_style:
    snippet = question["snippet"]
    gold = question["gold"]
    result = check_if_present(snippet, chunks)
    if result:
        print(gold, "snippet hit")
    else :
        print("snippet missing")

#any(snippet in chunk["text"] for chunk in chunks)
start_time = time.perf_counter()
vector_index_texts = model.encode(index_text_list, batch_size=32, show_progress_bar=True)
end_time = time.perf_counter()
print("total_time",start_time - end_time)
index_tests_length = np.linalg.norm(vector_index_texts, axis=1, keepdims=True)

normalise_index_texts = vector_index_texts /index_tests_length 
np.save("embeddings.npy", normalise_index_texts)
with open("chunk.json", "w") as f:
    json.dump(chunks, f)
def retrieve(question, k):
   question = question["question"]

   vector_question = model.encode(question)
   question_length = np.linalg.norm(vector_question)

   normalise_question = vector_question / question_length

   scores = (normalise_index_texts @ normalise_question)

   top_indices = np.argsort(scores)[::-1][:k]

   return top_indices


for question in test_style:
    print(retrieve(question, 3))
    print(retrieve(question, 2))
    print(retrieve(question, 1))



