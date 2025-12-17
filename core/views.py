import os
import pandas as pd
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login           
from .forms import UploadFileForm, SignUpForm   
from .models import DataFile
from .services.analyzer import analyze_csv, generate_chart

def landing_page(request):
    """Page vitrine (Marketing) accessible à tous"""
    return render(request, 'core/landing.html')

def home(request, file_id=None):
    """
    Page principale d'analyse.
    Peut être appelée :
    1. Vide (Upload)
    2. Avec un file_id (Ré-analyse d'un fichier existant)
    3. En POST (Nouvel upload)
    """
    analysis_results = None
    current_file_id = file_id # ID passé dans l'URL 
    initial_chart = None

    # Cas 1 : Nouvel Upload via formulaire
    if request.method == 'POST' and not file_id:
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            data_file = form.save(commit=False)
            # SI l'utilisateur est connecté, on attache le fichier à son compte
            if request.user.is_authenticated:
                data_file.user = request.user

            data_file.save()
            
            # ... suite du code (analyse, etc.) inchangée ...
            current_file_id = data_file.id
            analysis_results = analyze_csv(data_file.file.path)


    # Cas 2 : Ré-ouverture d'un fichier existant (depuis le Dashboard)
    elif current_file_id:
        data_file = get_object_or_404(DataFile, id=current_file_id)
        # On pré-remplit le formulaire (visuellement seulement)
        form = UploadFileForm() 
        analysis_results = analyze_csv(data_file.file.path)

        try:
            df = pd.read_csv(data_file.file.path)
            # On cherche les colonnes numériques
            numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
            
            if len(numeric_cols) > 0:
                x_default = df.columns[0]
                y_default = numeric_cols[0]

                initial_chart = generate_chart(data_file.file.path, 'line', x_default, y_default)
        except Exception as e:
            print(f"Pas de graphique auto : {e}")

    # Cas 3 : Page vide
    else:
        form = UploadFileForm()

    return render(request, 'core/home.html', {
        'form': form,
        'results': analysis_results,
        'file_id': current_file_id,
        'initial_chart': initial_chart
    })


@login_required # <-- Interdit l'accès si pas connecté

def dashboard(request):
    """Liste tous les fichiers uploadés"""
    files = DataFile.objects.all().order_by('-uploaded_at')
    return render(request, 'core/dashboard.html', {'files': files})

@login_required
def delete_file(request, pk):
    """Supprime un fichier (Appelé par HTMX)"""
    data_file = get_object_or_404(DataFile, pk=pk)
    
    # Supprimer le fichier physique du disque
    if data_file.file:
        if os.path.isfile(data_file.file.path):
            os.remove(data_file.file.path)
    
    # Supprimer l'entrée en base de données
    data_file.delete()
    
    # Retourne une réponse vide (HTMX supprimera la ligne du tableau HTML)
    return HttpResponse("")

# --- VUE HTMX POUR LE GRAPHIQUE (Inchangée) ---
def create_chart_view(request):
    file_id = request.POST.get('file_id')
    chart_type = request.POST.get('chart_type')
    x_col = request.POST.get('x_col')
    y_col = request.POST.get('y_col')

    data_file = get_object_or_404(DataFile, id=file_id)
    chart_json = generate_chart(data_file.file.path, chart_type, x_col, y_col)
    
    return render(request, 'core/partials/chart_area.html', {'chart_json': chart_json})

# ----------------- SIGNUP -------------------
def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    
    return render(request, 'registration/signup.html', {'form': form})