
def calcula_desconto(total_compras):
        if total_compras < 0:
            raise ValueError('Não pode valor negativo')
        
        if total_compras < 100:
            return False

        if total_compras >= 500:
            return 20

        if total_compras >= 100:
            return 10
    

