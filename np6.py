import pandas as pd
import numpy as np
print("---1. Series and Dataframe--- ")
s= pd.Series([10,20,30,40,50],name="Numbers")
print(f"simple series:\n{s}\n")

data={
			'city': ['Mumbai','delhi','Chennai','Kolkata'],
			'Population': [20,10,11,15],
			'Area in km': [603, 1484, 400, 105]
			}
df=pd.DataFrame(data)
print(f"Data frame created from dictionary : \n{df}")
print(f"---Multilevel index series---")
index_tuples={
								('GroupA','item1'),('GroupA','item2'),
								('GroupB','item1'),('GroupB','item2'),
							}
multi_index = pd.MultiIndex.from_tuples(index_tuples,names=['Group','Item'])
multilevel_s= pd.Series([100,200,300,400],index = multi_index)
print(f"Multi-Level index series : \n {multilevel_s}\n")
print(f"Accessing data from 'Group A':")
print(multilevel_s.loc['GroupA'])