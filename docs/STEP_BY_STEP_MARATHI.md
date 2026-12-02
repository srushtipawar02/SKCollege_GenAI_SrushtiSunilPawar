# InsureAI – Step-by-Step Explanation (Marathi)

## 1. Project काय करतो?
User insurance policy PDF upload करतो. App त्या PDF मधील मजकूर वाचतो. User प्रश्न विचारतो. RAG pipeline त्या प्रश्नाशी संबंधित मजकूर शोधते आणि LLM ला तो मजकूर देऊन उत्तर तयार करवते. उत्तरासोबत PDF मधील page number आणि वापरलेला मजकूर दाखवला जातो.

## 2. प्रत्येक File चे काम

- `app.py`: Streamlit website, PDF upload, buttons, question box, answers आणि chat history.
- `app/rag_pipeline.py`: PDF वाचणे, chunks बनवणे, embeddings, FAISS search आणि Ollama model call.
- `app/prompts.py`: AI ला कोणत्या नियमांनुसार उत्तर द्यायचे ते prompt मध्ये लिहिले आहे.
- `app/utils.py`: PDF file योग्य आहे का आणि size limit मध्ये आहे का ते तपासते.
- `requirements.txt`: Project चालवण्यासाठी लागणाऱ्या Python packages ची यादी.
- `README.md`: Installation, GitHub, tests आणि project documentation.

## 3. RAG चे सहा टप्पे

### Step A – Loading
`fitz.open()` वापरून PDF उघडतो. प्रत्येक page मधून text घेतो. Page number जतन करतो, त्यामुळे उत्तराच्या स्रोताचा page दाखवता येतो.

### Step B – Chunking
मोठा मजकूर लहान भागांत विभागतो. या project मध्ये या आवृत्तीत साधारण 180 words चा chunk आणि 30 words overlap ठेवला आहे. Embedding model ची input मर्यादा लक्षात घेऊन chunks लहान ठेवले आहेत. Overlap मुळे दोन भागांच्या सीमेवरची माहिती हरवण्याची शक्यता कमी होते.

### Step C – Embeddings
`SentenceTransformer` मधील आधीपासून train केलेला `all-MiniLM-L6-v2` model प्रत्येक chunk चे numerical vector तयार करतो. आपण स्वतः model train करत नाही.

### Step D – Vector Search
FAISS vectors memory मध्ये ठेवतो. User question चा vector तयार करून सर्वात जवळचे chunks शोधतो. या demo मध्ये `IndexFlatIP` आणि normalized vectors वापरल्यामुळे inner-product similarity वापरली जाते.

### Step E – Retrieval
सर्वात संबंधित 2 ते 6 passages निवडले जातात. Similarity score खूप कमी असल्यास तो passage वगळला जातो; तरीही उत्तराची मूळ PDF मधून पडताळणी आवश्यक आहे. प्रत्येक passage सोबत PDF page number ठेवला जातो.

### Step F – Generation
`build_answer_prompt()` प्रश्न आणि retrieved passages एकत्र करतो. Prompt मध्ये AI ला फक्त दिलेल्या evidence वरून उत्तर द्यायला सांगितले आहे. Ollama मधील `llama3.2` model उत्तर तयार करतो.

## 4. Advanced Features कसे समजावायचे?

1. **Page references:** प्रत्येक chunk सोबत page number ठेवला आहे; त्यामुळे वापरकर्ता मूळ PDF तपासू शकतो.
2. **Not-found handling:** Prompt मध्ये माहिती नसेल तर स्पष्टपणे not found सांगण्याचा नियम आहे. तरीही model च्या उत्तराची पडताळणी करणे आवश्यक आहे.
3. **Marathi/English:** Sidebar मधील language निवड prompt मध्ये जाते.
4. **Policy summary:** Coverage, waiting period, exclusions, eligibility आणि claims यांचा evidence-based सारांश तयार होतो.
5. **Suggested questions:** सुरुवातीला सामान्य policy प्रश्नांचे quick buttons दिले आहेत.
6. **Chat history:** चालू Streamlit session मधील प्रश्न आणि उत्तरे session state मध्ये ठेवली जातात.

## 5. Viva साठी महत्त्वाचे प्रश्न

**Q1. RAG म्हणजे काय?**  
RAG म्हणजे Retrieval-Augmented Generation. आधी document मधून relevant माहिती retrieve केली जाते आणि नंतर ती माहिती वापरून LLM उत्तर तयार करतो.

**Q2. Embedding म्हणजे काय?**  
Text चे अर्थाशी संबंधित numerical vector representation म्हणजे embedding.

**Q3. Chunking का करतो?**  
मोठा document लहान भागांत विभागल्याने relevant माहिती शोधणे सोपे होते आणि model ला मर्यादित संदर्भ देता येतो.

**Q4. FAISS काय करते?**  
FAISS vector similarity search करून प्रश्नाशी जवळचे text chunks शोधते.

**Q5. LLM ला पूर्ण PDF का देत नाही?**  
पूर्ण PDF मोठा असू शकतो. RAG मध्ये प्रश्नाशी संबंधित भागच model ला दिले जातात.

**Q6. Hallucination म्हणजे काय?**  
Model ने source मध्ये नसलेली किंवा चुकीची माहिती आत्मविश्वासाने सांगणे. Evidence-only prompt आणि source display मदत करतात; पण पूर्ण हमी देत नाहीत.

**Q7. हा project scanned PDF वर चालतो का?**  
सध्याची आवृत्ती text-based PDF साठी आहे. Scanned PDF साठी OCR feature जोडावा लागेल.

**Q8. API key लागते का?**  
या आवृत्तीत Ollama local model वापरला आहे, त्यामुळे paid cloud API key लागत नाही. Ollama आणि model install करणे आवश्यक आहे.

**Q9. FAISS database कायम save होतो का?**  
नाही. सध्याच्या आवृत्तीत FAISS index memory मध्ये असतो आणि app restart झाल्यावर पुन्हा PDF process करावा लागतो.

**Q10. हा project insurance claim मंजूर करतो का?**  
नाही. तो फक्त policy document समजावतो. Claim approval insurer ठरवतो.

## 6. Demo Video ची 3–5 मिनिटांची रूपरेषा

1. 0:00–0:30 – Project title आणि problem.
2. 0:30–1:00 – PDF upload आणि process.
3. 1:00–2:15 – किमान 3 प्रश्न विचारून answers आणि source pages दाखवा.
4. 2:15–2:45 – PDF मध्ये नसलेला प्रश्न विचारा आणि not-found behavior दाखवा.
5. 2:45–3:45 – Loading, chunking, embeddings, FAISS retrieval आणि generation समजवा.
6. शेवटी – मर्यादा आणि निष्कर्ष.

महत्त्वाचे: Demo मध्ये स्वतःच्या निवडलेल्या policy PDF वर खरोखर test करूनच answers दाखवा. खोटे test results लिहू नका.
