import time

print("=========")
print("bem vindo a oficina de chatbot!")
print("=========")
time.sleeep(1)

# O "Coração" do bot(loop que mantém ele vivo)
while True:
   print("\n--------------------------------")
   print("ola! eu sou o ferbot. como posso te ajudar hoje?")
   print("1 - horarios de aulas")
   print("2 - calendario de provas")
   print("3 - falar com a secretaria")
   print("4 - desligar o bot")
   print("\n----------------------------------")

   # O "Ouvindo" do bot(captura o que o usuario digita)
   opcao = input("digite o numero da sua opção: ")

   # O "cérebro" do bot (tomada de decisão)
   if = opcao =="1"
      print("\n As aulas acontecem de segunda a sexta")

      elif opcao == "2"
         print("\n As semanas de prova serão na primeira semana de Julho")

     elif opcao == "3"
         print("\n Para falar com a secretaria, ligue para(44 9999-9999)")

     elif opcao == "4"
         print("\n Ferbot: obrigado por conversar comigo, tchau!")
         break # quebra o loop e desliga o bot.

    else:
        print("\n Opção inválida! digite um numero 1 a 4, por favor")

    time.sleep(1.5) # Dá uma pausa para o bot parecer "humano"
