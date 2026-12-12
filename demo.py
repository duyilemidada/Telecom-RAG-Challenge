import numpy as np

M = np.array([[3.0, 4.0],
              [1.0, 0.0],
              [6.0, 8.0]])

print(M.shape)                                         # what shape?, its a how many arrows and number in list  , arrow is a list containing each numbers like 0.9 so arrow is [0.0, 0.9] - here is 1 arrow , 2 numbers each, shape is (1, 2)  for this case so for the intial example above shape (3, 2) - three arrows, two numbers  for each arrow
print(np.linalg.norm(M, axis=1))                       # axis=1 means "go along each ROW": one length per arrow #so go like 3.0 * 3.0 + 4.0*4.0 = 25 ,25**0.5
print(np.linalg.norm(M, axis=1, keepdims=True).shape)  # keepdims=True keeps it as a column (3, 1)
print(M / np.linalg.norm(M, axis=1, keepdims=True))    # the column lets each row be divided by ITS OWN length -you said this gives an arrow pointing the same way but im confused here , sorry the entire attempt is still a mess 