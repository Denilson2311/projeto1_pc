import math
import random
import datetime
import statistics
import locale

locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
#entradas
capital = float(input('Capital inicial: '))
aporte = float(input('Aporte mensal: '))
meses = float(input('Prazo(meses): '))
cdi_anual = float(input('CDI anuaul %: '))/100
perc_cdb = float(input('Percentual do CDI - CDB(%): '))/100
perc_lci = float(input('Percentual do CDI - LCI (%): '))/100
taxa_fii = float(input('Rentabilidade do FII (%): '))/100
meta = float(input('Meta financeira (R$): '))

#Conversão do CDI
cdi_mensal = math.pow((1+cdi_anual), 1/12) - 1
#total investido
total_investido = capital + (aporte * meses)

#CDB
taxa_cdb = cdi_mensal * perc_cdb
montante_cdb = (capital * math.pow((1+taxa_cdb),meses))+(aporte * meses)
lucro_cdb = montante_cdb - total_investido
montante_cdb_liquido = total_investido + (lucro_cdb * 0.85)

#LCI/LCI
taxa_lci = cdi_mensal * perc_lci
montante_lci = (capital * math.pow((1+taxa_lci),meses))+(aporte * meses)


#poupança
taxa_poupanca = 0.005
montante_poupança = (capital * math.pow((1+taxa_poupanca),meses))+(aporte * meses)

#FII
fii1 = (capital * math.pow((1+taxa_fii), meses))+(aporte * meses)
fii2 = (capital * math.pow((1+taxa_fii), meses))+(aporte * meses)
fii3 = (capital * math.pow((1+taxa_fii), meses))+(aporte * meses)
fii4 = (capital * math.pow((1+taxa_fii), meses))+(aporte * meses)
fii5 = (capital * math.pow((1+taxa_fii), meses))+(aporte * meses)
montante_fii = (capital * math.pow((1+taxa_fii),meses))+(aporte * meses)
variacao = random.uniform( -0.003,0.03)
montante_fii_variacao = montante_fii * (1+variacao)

#Estatisticas
media = statistics.mean((fii1,fii2,fii3,fii4,fii5))
mediana = statistics.median((fii1,fii2,fii3,fii4,fii5))
desvio = statistics.stdev((fii1,fii2,fii3,fii4,fii5))

#Data de resgate
data_atual = datetime.datetime.now()
dias = meses * 30
data_resgate = data_atual + datetime.timedelta(days=dias)

#formatação monetaria
capital_formatado = locale.currency(capital, grouping=True)
aporte_formatado = locale.currency(aporte, grouping=True)
total_investido_formatado = locale.currency(total_investido, grouping=True)

montante_cdb_formatado = locale.currency(montante_cdb_liquido, grouping=True)
montante_lci_formatado = locale.currency(montante_lci, grouping=True)
montante_poupança_formatado = locale.currency(montante_poupança, grouping=True)

media_formatado = locale.currency(media, grouping=True)
mediana_formatado = locale.currency(mediana, grouping=True)
desvio_formatado = locale.currency(desvio, grouping=True)

meta_formatada = locale.currency(meta, grouping=True)
#grafico de barras 

blocos_cdb = int(montante_cdb_liquido / 1000)
blocos_lci = int(montante_lci / 1000)
blocos_poupanca = int(montante_poupança / 1000)
blocos_fii = int(media / 1000)

barra_cdb = '#' * blocos_cdb
barra_lci = '#' * blocos_lci
barra_poupanca = '#' * blocos_poupanca
barra_fii = '#' * blocos_fii

#Relatorio
print("\nRelatorio de investimentos")

print('capita inicial', capital_formatado)
print('aporte mensal', aporte_formatado)
print('total investido', total_investido_formatado)
print('cdb (liquido)', montante_cdb_formatado)
print('lci/lca:', montante_lci_formatado)
print('poupança:', montante_poupança_formatado)
print('media:', media_formatado)
print('mediana:', mediana_formatado)
print('desvio:', desvio)
print('meta financeira:', meta_formatada)
print("data de resgate:", data_resgate.strftime ('%d/%m/%Y'))

#Grafico
print('cdb:      ', barra_cdb)
print('LCI/LCA:       ', barra_fii)
print('poupança:        ', barra_poupanca)
print('fii:             ', barra_fii)

