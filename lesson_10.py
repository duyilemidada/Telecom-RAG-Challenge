#Predict: if split_into_chunks ran on this file's words with size=60 and overlap=10, where would the cuts fall in the snippet you pasted? Would the heading ### 11.3.3 VAL UE configuration data stay with its first sentence? - so that 60 words in a chunk , gets previous 10 words if i is not 0, - no the words before are more than 60, you mean first chunk, everything will be scattered across cunks
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
import tiktoken
enc = tiktoken.get_encoding("cl100k_base")   # the tokenizer the organisers use for scoring


labelled = [
    {"question": "What will ensure exchange of position details across frontend and backend for sector-specific software utilization?", "gold": "4.3.2"},
    {"question": "What facilitates the position record capture and extraction?", "gold": "4.3.2"},
    {"question": "Within the domain-specific software tier, which component interacts with the application backend via a standardized connection protocol?", "gold": "6.2"},
    {"question": "What facilitates both one-to-one and one-to-many transmission methods?", "gold": "6.2"},
    {"question": "How do multiple backend hosts coordinate to run the same service across a distributed architecture?", "gold": "6.2"},
    {"question": "Who submits personal credentials to the authentication host to verify access for a specialized application service?", "gold": "7.1"},
    {"question": "What is used to differentiate between end-users within a specialized application and stand for customer identity?", "gold": "7.2"},
    {"question": "In which administrative domains can service-enabling backend hosts be deployed, and how many application backends can they serve?", "gold": "8.2"},
    {"question": "What core platform operation provides positioning capabilities to one or several industry-specific software solutions?", "gold": "9.1"},
    {"question": "Which standardized interface connects the positioning frontend component to its corresponding positioning backend host?", "gold": "9.2.2"},
    {"question": "Which mobile core network function exposes northbound services to a group coordination backend under the Common API Framework?", "gold": "10.2.2"},
    {"question": "Besides communicating with its corresponding backend host, what peer-to-peer interaction does the group handling frontend support?", "gold": "10.2.4.2"},
    {"question": "How does the client-side component responsible for system settings exchange setup parameters with its corresponding backend host?", "gold": "11.2.4.2"},
    {"question": "What role does the central settings backend play in provisioning mobile network parameters across one or more specialized applications?", "gold": "11.2.4.3"},
    {"question": "What specific details must a specialized application backend include when sending a provisioning request to the authentication host?", "gold": "12.3.4.2"},
    {"question": "Under what conditions will an authentication host remove provisioned records upon receiving a deletion request from a specialized application backend?", "gold": "12.3.4.5"},
]

test_style = [
    # True / False examples
    {
        "question": "The SEAL shall enable sharing location data between client and server for vertical applications usage (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "gold": "4.3.2"
    },
    {
        "question": "The VAL-UU reference point supports only unicast delivery mode and does not support multicast delivery mode (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "gold": "6.2"
    },
    {
        "question": "A VAL user ID is unique per VAL service provider and can be used to access any SEAL service (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "gold": "7.2"
    },
    {
        "question": "The configuration management server configures one or more vertical applications with 3GPP system related provisioning information (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "gold": "11.2.4.3"
    },
    {
        "question": "The SEAL server(s) can be deployed in only the PLMN operator domain (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "gold": "8.2"
    },
    {
        "question": "The location management is a SEAL service that offers the location management related capabilities to only one vertical application (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "gold": "9.1"
    },
    {
        "question": "The Group management server does not act as authorized API invoker to consume services from the Core Network northbound API entities like NEF (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "gold": "10.2.2"
    },
    {
        "question": "The group management client do not interact with the group management server (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "gold": "10.2.4.2"
    }, 
    # Multiple-choice style examples (using exact spec terms)
    {
        "question": "Over which reference point does a SEAL server interact with another SEAL server for the same SEAL service in distributed deployments? A. VAL-UU B. SEAL-E C. LM-UU D. LM-S (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "gold": "6.2"
    },
    {
        "question": "Which function supports the location history store and retrieve capability? A. VAL client B. SEAL C. GMLC D. NEF (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "gold": "4.3.2"
    },
    {
        "question": "During a user authentication transaction, to which entity does the VAL user present the user identity? A. VAL server B. Configuration management server C. Identity management server D. Group management client (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "gold": "7.1"
    },
    {
        "question": "Which items must the VAL server include in a provisioning request message to the identity management server? A. Only VAL server ID B. VAL server identity, security credentials, and service provider specific information C. Location history only D. Group management keys (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "gold": "12.3.4.2"
    },
   
    {
        "question": "The location management client communicates with the location management server over what? A. The LM-UU reference point B. LM-C reference point C. Val server line D. The believers line (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "gold" : "9.2.2"
    },
    {
        "question": "The configuration management client functional entity acts as the application client for what type of transactions A. configuration B. payment C. loan D. grant (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "gold": "11.2.4.2"
    },
    {
        "question":  "To delete provisioning information the VAL server sends a request message to what A. loan management server B. identity management server C. road safety commission database D. The president's phone (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "gold": "12.3.4.5"
    }
    
    
    # Add ~7 more below using your remaining passages (8.2, 9.1, 9.2.2, 10.2.2, 10.2.4.2, 11.2.4.2, 12.3.4.5)!
]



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

def check_heading(sections, clause_no):
  for sec in sections:
    heading_clause_no =  clause_number(sec["heading"])
    if clause_no == heading_clause_no :
        return sec["text"]
section_text = check_heading(sections, "9.3.11.2")
clean_block_list = blocks(section_text)

number_of_blocks = len(clean_block_list)
print(number_of_blocks)
for block in clean_block_list:
    number_of_words =  len(block.split())
    print(number_of_words)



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

def pack_texts(units, budget):
    current_words = 0 # so for a unit if unit size and current_word is greater than budget and unit(s) already exist in side current group , join items in current group with line breaks , append that to groups , empty current group so that we can add units in next iteration , set current words to zero, so for next if like unit size is 30 , current words is zero and budget is 100 it does to else we increase current words by unit size , append unit to current group 
    current_group = []
    groups = []
    for unit in units:
        unit_size = len(unit.split())
        
        unit_size_plus_current_words_sum  = unit_size + current_words
        if current_group and unit_size_plus_current_words_sum > budget:
            result = "\n\n".join(current_group)
            groups.append(result)
            current_group = []
            current_words = 0
        current_words = current_words + unit_size
        current_group.append(unit)
    if current_group:
        result = "\n\n".join(current_group)
        groups.append(result)
   
    return groups


for item in labelled:
  text = check_heading(sections, item["gold"]) 
  first_150_char = text[:150]
  print(first_150_char)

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

print("token count of passages with five passage",count_tokens(prompt_with_five_p))
print("token count of passages with two passage",count_tokens(prompt_with_two_p)) # for this i predict 19 token , 26 words
print("token count of passages with one passage",count_tokens(prompt_with_one_p))
print("token count of passages with zero passage",count_tokens(prompt_with_zero_p))

print("word count of passages with five passage",count_words(prompt_with_five_p))
print("word count of passages with two passage",count_words(prompt_with_two_p))
print("word count of passages with one passage",count_words(prompt_with_one_p))
print("word count of passages with zero passage",count_words(prompt_with_zero_p))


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
    print("number of token for 15 lines from Annex 5 cleaned ",count_tokens(cleaned_first_15_line_text))