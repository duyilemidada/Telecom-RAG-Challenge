# 200x faster
# and the q_new from last lesson i planned it to target passage 1 and that came first , its not really good but that was the goal 
# 200x faster
# and the q_new from last lesson i planned it to target passage 1 and that came first , its not really good but that was the goal 
import numpy as np
import time
passage_vectors = [
    [0.8, 0.1],   # 0: AMF, registration and mobility management
    [0.1, 0.9],   # 1: SMF, PDU sessions and IP addresses
    [0.9, 0.1],   # 2: handover, phone moving between cells
    [0.1, 0.9],   # 3: UPF, forwarding data packets and internet
    [0.0, 0.6],   # 4: charging records for data sessions
]

q_hard_vector = [0.9, 0.1]
vector_passages = np.array(passage_vectors)# so we just turn to np array so that we can use numpy functions on it 
# so individual like 0.9 is an arrow ? - no its each coordinate in an arrow [0.9, 0.8] - arrow - each inside is coordinate

q = np.array(q_hard_vector)
lengths = np.linalg.norm(vector_passages, axis=1, keepdims=True) 

# A matrix: each ROW is one arrow. Shape (3, 2) = so 3 is no of  arrows in the list  
q_length = np.linalg.norm(q)

normalised_p =  vector_passages / lengths
normalised_q = q / q_length

scores = (normalised_p @ normalised_q)  # so this contains the score of each passage how high is how similar to q

indices = np.argsort(scores, descending=True)

fake_collection = np.random.rand(10000, 384).astype("float32")
random_q = np.random.rand(384).astype("float32")



fake_collection_array_length = np.linalg.norm(fake_collection,axis=1, keepdims=True)
random_q_array_length = np.linalg.norm(random_q)

normalise_fake_collection = fake_collection / fake_collection_array_length 

normalise_random_q = random_q / random_q_array_length
def cosine(a, b):
  # so for dot product b and b = like  [0.8, 0.1] # so that will a list? so get item in the list and compare ?
  
  dot = 0
  sq_a = 0
  sq_b = 0
  for x, y in zip(a, b): # so q loop through list a 
    dot = dot + x * y  # so muitpling each item of list against each other 
    sq_a = sq_a + (x *x)
    sq_b =  sq_b + (y* y)

  length_a = sq_a**0.5
  length_b = sq_b**0.5
  result = dot / (length_a * length_b)
  return result

def search_vectors(query_vector, passage_vectors, k=3):
  scored = []
  for index,  passage_vector in enumerate(passage_vectors):
    s =  cosine(passage_vector, query_vector) # so passage_vector is individual list in the passage_vectors list 
    scored.append((s, index))

  scored.sort(reverse=True)

  top = scored[:k]
  indices = []
  scores =  []

  for score, index in top:# so top is a list for each item in the list it as pair of score and index 
    indices.append(index)
    scores.append(score)
  return {
    "indices": indices,
     "scores": scores
  }

start = time.perf_counter()
search_vector_scores = search_vectors(random_q, fake_collection)
end = time.perf_counter()

print(search_vector_scores)
print("took", end - start)

start = time.perf_counter() 
fast_scores = (normalise_fake_collection @ normalise_random_q)
end = time.perf_counter()

top_fast_scores =   np.argsort(fast_scores)[::-1][:3]# higest first , take top 3

#(3,2) rows - is how many arrows in a list - thats three arrows and 2 is how many coordinate in each arrow
print(("top_fast_scores_indices" ,top_fast_scores))# look here and the above they are wrong thats why im getting the weird thing in terminal right and i ned to get te top three right 


#One correction about q_new: the SMF passage you targeted came second (0.212), and the AMF passage came first at 0.34. The question was also vague enough that it wasn't a fair test. The point is that retrieval can miss. - no i was targeting the AMF one - first one , tools - equipment and others and it  did it but you are right its vague , pretty sure i made many mistake in above attempts

print("took", end - start)

#Explain-back (the gate for this phase): without looking anything up, so we are trying retrieve words similar in meaning to how question / query from like a book or web search because we cant give the LLM the entire book at a time , so we encode the text as vectors , the model rate it based on how relevant it is to a topic as coordinates 1 if its high 0 if its not relevant then arrow is group of coordinates from 2 to whatever, we use the cosine function to get how the query score against the passages , the how search vectors get us the top scores, - which passages is most similar, we get those  passages and give the model