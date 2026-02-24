import matplotlib.pyplot as plt

meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Maio', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
vendas = [10, 35, 48, 17, 13, 96, 21, 63, 18, 54, 36, 23]
plt.figure(figsize=(8,5))
plt.plot(meses, vendas, color= 'pink', linestyle=':', marker='o', label='Vendas 2025')
plt.title('Vendas de 2025', fontsize=14)
plt.xlabel('Meses')
plt.ylabel('Vendas')
plt.grid(True)
plt.legend()

plt.savefig('grafico.png')
print('O gráfico foi salvo!')