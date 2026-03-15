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
montante_poupança = (capital * math.pow((1+taxa_poupanca),meses))+(aporte*meses)

#FII
fii1 = (capital * math.pow((1+taxa_fii), meses))+(aporte * meses)*(1 + random.uniform(-0.03,0.03))
fii2 = (capital * math.pow((1+taxa_fii), meses))+(aporte * meses)*(1 + random.uniform(-0.03,0.03))
fii3 = (capital * math.pow((1+taxa_fii), meses))+(aporte * meses)*(1 + random.uniform(-0.03,0.03))
fii4 = (capital * math.pow((1+taxa_fii), meses))+(aporte * meses)*(1 + random.uniform(-0.03,0.03))
fii5 = (capital * math.pow((1+taxa_fii), meses))+(aporte * meses)*(1 + random.uniform(-0.03,0.03))

#Estatisticas
media = statistics.mean((fii1,fii2,fii3,fii4,fii5))
mediana = statistics.median((fii1,fii2,fii3,fii4,fii5))
desvio = statistics.stdev((fii1,fii2,fii3,fii4,fii5))

#Data de resgate

data_atual = datetime.date.today
data_estimada = datetime.timedelta(days=30)
