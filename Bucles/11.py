def funcion_completa(
    juan,             
    daza="valor", 
    *pablo,           
    **gonzalez         
):
    print("Obligatorio:", juan)
    print("Opcional:", daza)
    print("args:", pablo)
    print("kwargs:", gonzalez)
funcion_completa(
    1,         
    2,         
    3, 4, 5,   
    x=10, y=20 
)