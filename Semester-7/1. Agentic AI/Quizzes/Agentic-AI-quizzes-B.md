Below are the questions only of the **three Agentic AI quizzes** of section B, with formatting cleaned up. 

# Quiz 1 — Simple RAG, MCP and LangGraph

*Date: 19 October 2026 · Time: 15 minutes*  
*Only the Simple RAG page was supplied.*

## A1. Embedding consistency [2 marks]

An app embeds all chunks with `all-MiniLM-L6-v2` (**384 dimensions**) and stores them. At query time, it embeds the question with `text-embedding-3-small` (**1536 dimensions**).

What goes wrong, and what rule prevents it?

## A2. Chunking [3 marks]

A splitter is created with:

```python
RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
```

a. Explain what each of the two parameters controls. **[2]**  
b. State one retrieval problem caused by chunks that are far too large. **[1]**

## A3. Repair the RAG pipeline [4 marks]

The code below runs without any error, but it is not a working RAG pipeline:

```python
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

prompt = ChatPromptTemplate.from_template(
    "Answer the question: {question}"
)

chain = prompt | llm

question = "How many leave days do I get?"
docs = retriever.invoke(question)

print(chain.invoke({"question": question}).content)
```

a. Explain what is wrong. **[2]**  
b. Rewrite the prompt and the chain so the retrieved chunks are used and the model is allowed to say it does not know. **[2]**

## A4. Citations [2 marks]

Your answers must cite the source file and page number—for example, `policy.pdf, page 4`.

Where in the pipeline must this information be attached, and how does it survive until answer time?

## A5. Failure diagnosis [2 marks]

Even when the correct document is in the index, a simple RAG system can still give a wrong answer.

Give **two different reasons**, each from a different pipeline stage.

---

# Quiz 2 — MCP and LangGraph

## Q1. Build a graph with a loop

**Scenario:** A support assistant answers a user’s question from a collection of documents and checks its own work.

The workflow searches the documents once, writes a draft answer from the result, asks the model to review the draft, and—if the review is poor—writes a new draft using the reviewer’s feedback. It repeats until the draft is good or the limit is reached.

Implement the following workflow:

1. The input is a single `question`. Node `search` calls `search_docs(question)` **once** and stores the chunks. If the list is empty, go straight to `give_up`.
2. Node `draft` writes an answer from the chunks using one LLM call. From the second pass onward, the prompt also contains **all feedback received so far**. Each execution of `draft` increases `revisions` by 1.
3. Node `review` makes one LLM call that must reply in this form:

   ```text
   <score 0–10>|<one-line feedback>
   ```

   For example:

   ```text
   3|too vague
   ```

   Store the score as an integer and append the feedback to a list that keeps every earlier feedback entry.

4. After `review`:
   - If `score >= 7`, go to `finish`.
   - Otherwise, if `revisions >= 3`, go to `give_up`.
   - Otherwise, go back to `draft`.

5. `finish` stores the last draft as `final`. `give_up` stores:

   ```text
   Not enough reliable information.
   ```

   as `final`. Both lead to the end.

The helper functions below are provided. **Do not implement them.**

```python
def search_docs(query: str) -> list[str]:
    """Provided. Returns a list of text chunks; may be empty."""
    ...

def llm(prompt: str) -> str:
    """Provided. Returns the model's reply as text."""
    ...
```

Write the complete code for:

a. The state—all fields, with the correct type and reducer for each field. **[3 marks]**

b. The five node functions—`search`, `draft`, `review`, `finish`, `give_up`—and the routing functions. **[6 marks]**

c. Building and compiling the graph: nodes, fixed edges and conditional edges with their path maps. **[4 marks]**

## Q2. Dry run

Run the graph below on the input shown in the last line.

Fill the table with the state **after each node execution, in order**. Use as many rows as needed; the table has room for five.

```python
from typing import TypedDict, Annotated
from operator import add

class S(TypedDict):
    n: int
    log: Annotated[list, add]   # reducer: operator.add
    notes: list                # no reducer

def a(s):
    return {
        "n": s["n"] + 1,
        "log": ["a"],
        "notes": ["x"]
    }

def b(s):
    return {
        "n": s["n"] + 1,
        "log": ["b"],
        "notes": ["y"]
    }

def c(s):
    return {"log": ["c"]}

def route(s):
    return "a" if s["n"] < 3 else "c"

g = StateGraph(S)

g.add_node("a", a)
g.add_node("b", b)
g.add_node("c", c)

g.add_edge(START, "a")
g.add_edge("a", "b")

g.add_conditional_edges(
    "b",
    route,
    {"a": "a", "c": "c"}
)

g.add_edge("c", END)

app = g.compile()

app.invoke({
    "n": 0,
    "log": [],
    "notes": []
})
```

| Step | Node run | `n` | `log` | `notes` |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

---

# Quiz 3 — Retrieval-Augmented Generation

## Q1(a). Fusion and reranking

For one query, vector search and keyword search using BM25 return these rankings, best first:

```text
Vector search: D3, D1, D5, D2
BM25 search:   D2, D3, D1, D4
```

Reciprocal Rank Fusion uses:

\[
score(d)=\sum \frac{1}{60+rank}
\]

Add one term for each list in which document \(d\) appears. A document missing from a list adds nothing for that list.

Complete the table:

| Document | RRF score |
|---|---|
| D1 | |
| D2 | |
| D3 | |
| D4 | |
| D5 | |

Name **one other technique** that uses the same fusion formula, and say what its input lists come from.

## Q1(b). Choose the variant

For each symptom, name the **one technique** that addresses it and explain the mechanism in one sentence.

Choose from:

- Rewrite–Retrieve–Read
- Multi-Query
- RAG Fusion
- HyDE
- Hybrid search
- Reranking
- Parent-child retrieval
- Contextual retrieval
- Corrective RAG
- Self-RAG
- Agentic RAG

| # | Symptom | Technique | Mechanism |
|---|---|---|---|
| 1 | Users type long, chatty questions; most of the text sent to the search is filler and the results are poor. | | |
| 2 | The question uses everyday words, but the Act uses formal wording, so the question vector is far from the right chunks. | | |
| 3 | Queries contain exact items such as “Section 302”; vector search ranks them badly while keyword search finds them. | | |
| 4 | The right chunk is at rank 14 of the top 20, but only the top 4 chunks reach the prompt. | | |
| 5 | The matching sentence is found, but the answer needs the paragraph around it, which fell into neighbouring chunks. | | |
| 6 | A chunk reads “The penalty is a fine of 500 rupees,” and neither the index nor the model can tell which Act it belongs to. | | |

## Q1(c). Error finding

The indexing and query code below runs, but the answers are wrong or it fails to start.

Assume the text splitter, Chroma and embedding classes are imported.

```python
splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=300
)

chunks = splitter.split_documents(pages)

index_emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

Chroma.from_documents(
    chunks,
    index_emb,
    persist_directory="db"
)

# --- later, in the query service ---

query_emb = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

store = Chroma(
    persist_directory="db",
    embedding_function=query_emb
)

docs = store.similarity_search(question, k=4)

context = "\n".join(
    d.metadata["source"] for d in docs
)

answer = llm(
    f"Answer using the context.\n{context}\n"
    f"Question: {question}"
)
```

1. Identify **three independent defects** and explain the failure each causes.
2. Write the corrected line or lines for each defect.

**Correction to my earlier LangGraph template:** Quiz 2 explicitly requires **empty search results → `give_up`**. My earlier template omitted that conditional branch.