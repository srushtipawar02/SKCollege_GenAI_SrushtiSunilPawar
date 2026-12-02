# InsureAI – Final Submission Checklist

ही checklist project च्या GitHub आणि demo submission आधी पूर्ण करा.

## Project run आणि live testing
- [ ] `.venv` तयार करून `pip install -r requirements.txt` यशस्वी झाले.
- [ ] Ollama सुरू आहे आणि `llama3.2` model उपलब्ध आहे.
- [ ] `streamlit run app.py` ने app उघडते.
- [ ] एक text-based, share करण्यास परवानगी असलेली insurance policy PDF upload करून Process केले.
- [ ] PDF मध्ये खरोखर असलेल्या किमान 3 प्रश्नांची उत्तरे तपासली.
- [ ] प्रत्येक उत्तरातील page number आणि retrieved evidence मूळ PDF शी जुळवले.
- [ ] PDF मध्ये नसलेला प्रश्न विचारून not-found वर्तन तपासले.
- [ ] Marathi आणि English answer modes तपासले.
- [ ] चुकीची/बनावट PDF आणि 20 MB पेक्षा मोठी PDF validation तपासली.
- [ ] प्रत्यक्ष निकाल README मधील Test results तक्त्यात लिहिले. निकाल अंदाजाने लिहू नका.

## GitHub
- [ ] Public repository चे नाव `SKCollege_GenAI_YourName` format मध्ये आहे.
- [ ] Project files आणि folders upload केले; फक्त ZIP upload केलेला नाही.
- [ ] `.venv`, `.env`, passwords, API keys, personal data commit केलेले नाहीत.
- [ ] `screenshots/` मध्ये app चे 2–3 खरे screenshots ठेवले.
- [ ] README मधील test results प्रत्यक्ष तपासणीनुसार भरले.
- [ ] AI-use disclosure स्वतःच्या प्रत्यक्ष वापरानुसार बदलले.
- [ ] Demo video ची Google Drive link README मध्ये जोडली आणि Anyone with the link – Viewer तपासले.

## Demo video (3–5 minutes)
- [ ] नाव, class, department आणि project title सांगितले.
- [ ] Problem आणि निवडलेली policy PDF दाखवली.
- [ ] Loading, chunking, embeddings, FAISS, retrieval, Ollama आणि Streamlit समजावले.
- [ ] किमान 3 प्रश्नांची live उत्तरे आणि source passages दाखवले.
- [ ] Document मध्ये नसलेला प्रश्न विचारून not-found behavior दाखवले.
- [ ] Video Google Drive वर upload करून link private/incognito window मध्ये तपासली.

## Competition submission
- [ ] README आणि repository अंतिम तपासले.
- [ ] Demo video link आणि repository link submission form मध्ये भरले.
- [ ] Official form: https://form.svhrt.com/6b0f433621acc2b392f6bc07

**महत्त्वाचे:** या ZIP मध्ये खरे screenshots, live test observations किंवा demo video link बनावटपणे जोडलेले नाहीत. ते तुमच्या स्वतःच्या run/test नंतरच जोडा.
