import pandas as pd
import plotly.express as px
import plotly.io as pio

def analyze_csv(file_path):
    """Analyse initiale : juste les stats et les noms de colonnes"""
    try:
        df = pd.read_csv(file_path)
        # Nettoyage basique des noms de colonnes (enlève les espaces)
        df.columns = df.columns.str.strip()

        table_classes = 'min-w-full text-sm text-left text-gray-500 border-collapse'
        
        # On génère le HTML avec ces classes
        preview_html = df.head(10).to_html(
            classes=table_classes,
            border=0,
            justify='left',
            index=False 
        )
        
        # On remplace les balises brutes par des balises stylisées via Python
        preview_html = preview_html.replace(
            '<thead>', '<thead class="text-xs text-gray-700 uppercase bg-gray-50 border-b">'
        ).replace(
            '<th>', '<th scope="col" class="px-6 py-3 font-bold">'
        ).replace(
            '<td>', '<td class="px-6 py-4 border-b hover:bg-gray-50 transition">'
        )
        
        summary = {
            'rows': df.shape[0],
            'cols': df.shape[1],
            'columns': df.columns.tolist(), 
            'missing_values': int(df.isnull().sum().sum()),
            'preview_html': preview_html,
            #'preview_html': df.head(5).to_html(classes='table-auto w-full text-left text-sm', border=0),
        }
        return summary
    except Exception as e:
        return None

def generate_chart(file_path, chart_type, x_col, y_col=None):
    try:
        df = pd.read_csv(file_path)
        df.columns = df.columns.str.strip()
        
        # Trier les données par l'axe X pour éviter les gribouillages en mode Ligne
        if x_col in df.columns:
            df = df.sort_values(by=x_col)

        fig = None
        
        # Création du graphique
        if chart_type == 'bar':
            fig = px.bar(df, x=x_col, y=y_col, title=f"{y_col} par {x_col}")
        elif chart_type == 'line':
            fig = px.line(df, x=x_col, y=y_col, title=f"Évolution de {y_col}")
        elif chart_type == 'scatter':
            fig = px.scatter(df, x=x_col, y=y_col, title=f"Corrélation {x_col} / {y_col}")
        elif chart_type == 'histogram':
            fig = px.histogram(df, x=x_col, title=f"Distribution de {x_col}")
        elif chart_type == 'pie':
            fig = px.pie(df, names=x_col, values=y_col, title=f"Répartition de {x_col}")

        if fig:
            # --- STYLE GRAPHIQUE ---
            fig.update_layout(
                template="plotly_white",
                autosize=True,
                margin=dict(l=40, r=40, t=60, b=40),
                paper_bgcolor="rgba(0,0,0,0)", 
                plot_bgcolor="rgba(0,0,0,0)", 
                font=dict(family="Inter, sans-serif", color="#1e293b"),
                title_font_size=20,
                hovermode="x unified",

                modebar=dict(
                    bgcolor='rgba(255, 255, 255, 1)',  # Fond BLANC Opaque
                    color='#94a3b8',                   # Couleur des icônes (gris clair style Tailwind slate-400)
                    activecolor='#3b82f6'              # Couleur au survol (Bleu primary)
                )
            )
            # Amélioration des axes
            fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='#e2e8f0')
            fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#e2e8f0')
            
            return pio.to_json(fig)
            
    except Exception as e:
        print(f"Erreur graphe: {e}")
        return None
    
    return None