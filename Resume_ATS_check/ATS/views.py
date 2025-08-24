import os
import docx2txt
from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def analyze_resume(request):
    result = None

    if request.method == 'POST':
        uploaded_resume = request.FILES['resume']
        job_role = request.POST['job_role']
        job_description = request.POST['job_description']

        fs = FileSystemStorage()
        filename = fs.save(uploaded_resume.name, uploaded_resume)
        file_path = fs.path(filename)

        try:
            if filename.endswith('.pdf'):
                import PyPDF2
                with open(file_path, 'rb') as f:
                    reader = PyPDF2.PdfReader(f)
                    resume_text = ''
                    for page in reader.pages:
                        resume_text += page.extract_text()
            elif filename.endswith('.docx'):
                resume_text = docx2txt.process(file_path)
            else:
                resume_text = uploaded_resume.read().decode('utf-8')

            text_corpus = [resume_text, job_description]
            vectorizer = TfidfVectorizer()
            vectors = vectorizer.fit_transform(text_corpus)
            similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0] * 100

            result = {
                'job_role': job_role,
                'similarity': round(similarity, 2),
                'match_status': 'Good Match' if similarity >= 60 else 'Needs Improvement'
            }

        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    return render(request, 'analyze.html', {'result': result})
