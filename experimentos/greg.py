import numpy as np
import plotly.graph_objects as go


def criar_esfera(x0, y0, z0, raio, cor, nome):
  u, v = np.mgrid[0 : 2 * np.pi : 20j, 0 : np.pi : 10j]
  x = x0 + raio * np.cos(u) * np.sin(v)
  y = y0 + raio * np.sin(u) * np.sin(v)
  z = z0 + raio * np.cos(v)
  return go.Surface(
      x=x,
      y=y,
      z=z,
      colorscale=[[0, cor], [1, cor]],
      showscale=False,
      name=nome,
      hoverinfo='name',
  )


# Exemplo: Molécula de Água (H2O)
fig = go.Figure()

# Oxigênio (centro) e Hidrogênios
fig.add_trace(criar_esfera(0, 0, 0, 0.5, 'red', 'Oxigênio (O)'))
fig.add_trace(criar_esfera(0.76, 0.58, 0, 0.3, 'white', 'Hidrogênio (H)'))
fig.add_trace(criar_esfera(-0.76, 0.58, 0, 0.3, 'white', 'Hidrogênio (H)'))

# Ligações químicas
fig.add_trace(
    go.Scatter3d(
        x=[0, 0.76, None, 0, -0.76],
        y=[0, 0.58, None, 0, 0.58],
        z=[0, 0, None, 0, 0],
        mode='lines',
        line=dict(color='gray', width=8),
        showlegend=False,
    )
)

fig.update_layout(
    scene=dict(
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
        bgcolor='rgb(20, 20, 20)',
    ),
    margin=dict(l=0, r=0, b=0, t=0),
)

fig.show()