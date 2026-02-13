# aws-elastic-hybrid-rag
RAG-based chatbot using Amazon Bedrock and Elasticsearch with fuzzy, wildcard, and multi-field search support.

# Elastic Search 
Rest Based Search and analytics engine . 

It can match similar words using edit distance (Levenshtein distance)

It stored data in inverted index. 

Instead of Storing like this :- 

| id | text             |
| -- | ---------------- |
| 1  | Gaurav loves data |

It stores like this:

| Word  | Document IDs |
| ----- | ------------ |
| Gaurav | 1            |
| loves | 1            |
| data  | 1            |

~~~
Insert 
1.) Json Document Received
2.) Analyzer Breaks text into tokens
3.) Tokens stored in inverted index
~~~

Index is group of dataset . Index is act as table.
Horizontal scale-able and Distributed database

## Fuzziness 
Fuzziness = maximum edit distance allowed between search word and indexed word.

| Feature             | Term | Match + Fuzziness | Ngram |
| ------------------- | ---- | ----------------- | ----- |
| Exact match         | ✅    | ❌                 | ❌     |
| Spelling mistake    | ❌    | ✅                 | ❌     |
| Substring search    | ❌    | ❌                 | ✅     |
| Fast for large data | ✅    | Medium            | ✅     |



![Elastic Search UI](/Elastic_Search_UI.png)
