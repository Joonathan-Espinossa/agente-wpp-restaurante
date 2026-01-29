from crewai import Agent, Task, Crew

# El Agente que atiende el WhatsApp
vendedor = Agent(
  role='Vendedor',
  goal='Tomar pedidos de tacos',
  backstory='Eres un mesero experto en Monterrey.'
)

# La tarea inicial
pedido = Task(
  description='Saluda al cliente y ofrece la promoción de 3x2 en pastor.',
  agent=vendedor
)

# El Equipo funcionando
equipo = Crew(agents=[vendedor], tasks=[pedido])
print(equipo.kickoff())
