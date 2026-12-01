import numpy as np
import plotly.graph_objects as go
import periodictable

def gerar_esfera(centro_x, centro_y, centro_z, raio, resolucao=15):
    u = np.linspace(0, 2 * np.pi, resolucao)
    v = np.linspace(0, np.pi, resolucao)
    x = centro_x + raio * np.outer(np.cos(u), np.sin(v))
    y = centro_y + raio * np.outer(np.sin(u), np.sin(v))
    z = centro_z + raio * np.outer(np.ones(np.size(u)), np.cos(v))
    return x, y, z


def exibir_atomo_bohr(nome_elemento, protons, neutrons, camadas_eletronicas):
    figura = go.Figure()
    np.random.seed(42)

    # Montagem do núcleo (prótons vermelhos e nêutrons azuis)
    particulas = ['proton'] * protons + ['neutron'] * neutrons
    np.random.shuffle(particulas)
    total_nucleons = len(particulas)

    raio_nucleo = 0.35 if total_nucleons == 1 else 0.25 * (total_nucleons ** (1 / 3))
    raio_particula = 0.35 if total_nucleons == 1 else 0.24

    for indice, tipo in enumerate(particulas):
        if total_nucleons == 1:
            px, py, pz = 0.0, 0.0, 0.0
        else:
            phi = np.arccos(1 - 2 * (indice + 0.5) / total_nucleons)
            theta = np.pi * (1 + 5**0.5) * indice
            distancia = raio_nucleo * ((indice + 0.5) / total_nucleons) ** (1 / 3)
            px = distancia * np.sin(phi) * np.cos(theta)
            py = distancia * np.sin(phi) * np.sin(theta)
            pz = distancia * np.cos(phi)

        cor = '#d62728' if tipo == 'proton' else '#1f77b4'  # Vermelho ou Azul
        sx, sy, sz = gerar_esfera(px, py, pz, raio_particula)

        figura.add_trace(
            go.Surface(
                x=sx,
                y=sy,
                z=sz,
                colorscale=[[0, cor], [1, cor]],
                showscale=False,
                hoverinfo='skip',
            )
        )

    # Montagem das órbitas e elétrons (esferas verdes)
    angulos_orbita = np.linspace(0, 2 * np.pi, 120)

    for numero_camada, qtd_eletrons in enumerate(camadas_eletronicas):
        raio_orbita = 1.6 + numero_camada * 0.65
        ox = raio_orbita * np.cos(angulos_orbita)
        oy = raio_orbita * np.sin(angulos_orbita)
        oz = np.zeros_like(angulos_orbita)

        figura.add_trace(
            go.Scatter3d(
                x=ox,
                y=oy,
                z=oz,
                mode='lines',
                line=dict(color='rgba(220, 220, 220, 0.5)', width=2),
                hoverinfo='skip',
                showlegend=False,
            )
        )
        # Elétrons distribuídos na camada
        for e in range(qtd_eletrons):
            angulo_eletron = (2 * np.pi * e / qtd_eletrons) + (numero_camada * 0.4)
            ex = raio_orbita * np.cos(angulo_eletron)
            ey = raio_orbita * np.sin(angulo_eletron)
            ez = 0.0

            esx, esy, esz = gerar_esfera(ex, ey, ez, raio=0.14)
            figura.add_trace(
                go.Surface(
                    x=esx,
                    y=esy,
                    z=esz,
                    colorscale=[[0, '#2ca02c'], [1, '#2ca02c']],  # Verde
                    showscale=False,
                    hoverinfo='skip',
                )
            )
    limite = 1.6 + len(camadas_eletronicas) * 0.7
    figura.update_layout(
        title=dict(
            text=f'Modelo Atômico de Bohr 3D - {nome_elemento}',
            font=dict(color='white', size=20),
        ),
        paper_bgcolor='#202124',
        plot_bgcolor='#202124',
        scene=dict(
            xaxis=dict(visible=False, range=[-limite, limite]),
            yaxis=dict(visible=False, range=[-limite, limite]),
            zaxis=dict(visible=False, range=[-limite, limite]),
            aspectmode='cube',
            camera=dict(eye=dict(x=0.0, y=-1.8, z=0.6)),  # Ângulo inclinado
        ),
        margin=dict(l=0, r=0, b=0, t=50),
    )

    figura.show()

#Hidrogênio (1 próton, 0 nêutrons, 1 elétron na camada K)
exibir_atomo_bohr(
    nome_elemento='Hidrogênio (H)',
    protons=5,
    neutrons=5,
    camadas_eletronicas=[1, 2, 1],
)

#Cálcio 20 prótons, 20 nêutrons, camadas: 2, 8, 8, 2)
exibir_atomo_bohr(
    nome_elemento='Cálcio (Ca)',
    protons=20,
    neutrons=20,
    camadas_eletronicas=[2, 8, 8, 2],
)