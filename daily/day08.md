\# Day 8 – Document Summarization



\## 1. Objective

Learn how to load documents and summarize PDF files, text files, and web pages using AI.



\## 2. What I Learned



\### LangChain Documents

A Document contains:

\- `page\_content`: Actual text inside the document.

\- `metadata`: Extra information such as filename, page number, and document type.



\### Document Loaders

\- PDF Loader: Extracts text from PDF files.

\- Text Loader: Reads TXT files.

\- Web Loader: Extracts readable text from websites.



\### Stuff Summarization

\- Sends the document text to the AI in one request.

\- Simple and fast for short documents.

\- Can exceed token limits with large documents.



\### Map-Reduce Summarization

\- Divides a large document into smaller chunks.

\- Summarizes each chunk separately.

\- Combines the summaries into one final summary.

\- Useful for longer documents.



\## 3. Practical Implementation



Created `studybuddy/loaders.py` to load PDF, TXT, and web documents.



Created summarization functions in `studybuddy/chains.py`:

\- `summarise\_chain()`

\- `map\_reduce\_summarise()`



Updated `app.py` with a \*\*Summarise My Notes\*\* feature.



\## 4. Testing Results



| Test | Result |

|---|---|

| Load PDF document | Successful |

| Load TXT document | Successful |

| Load web page | Successful |

| Stuff summarization | Successful |

| Map-Reduce summarization | Successful |

| Streamlit application | Successful |



Note: Web Stuff summarization was tested with the first 16,000 characters to stay within the API token limit.



\## 5. Stuff vs Map-Reduce



| Stuff | Map-Reduce |

|---|---|

| Processes text in one request | Processes text in chunks |

| Faster for short documents | Better suited to long documents |

| May hit token limits | Handles larger documents |

| One main summarization request | Multiple summarization requests |



\## 6. Conclusion



Successfully implemented document loading and AI-powered summarization in StudyBuddy. The application can summarize PDF files, text files, and web pages using Groq AI.



