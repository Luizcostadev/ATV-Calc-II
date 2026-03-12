import sympy as sp

x = sp.symbols('x')

def integral_por_partes(f, u_escolhido):
    """Resolve integral por partes mostrando passos"""
    # Encontra dv = f / u
    dv = f / u_escolhido

    # Calcula du e v
    du = sp.diff(u_escolhido, x)
    v = sp.integrate(dv, x)

    # Aplica fórmula
    resultado = u_escolhido * v - sp.integrate(v * du, x)

    # Mostra passo a passo
    print(f"∫ {f} dx")
    print(f"u = {u_escolhido}, dv = {dv} dx")
    print(f"du = {du} dx, v = {v}")
    print(f"= {u_escolhido}·{v} - ∫ {v}·{du} dx")
    print(f"= {resultado} + C\n")

    return resultado

# Resolvendo as 3 integrais
print("1. ∫ x cos(x) dx")
integral_por_partes(x*sp.cos(x), x)

print("2. ∫ x² e^x dx")
integral_por_partes(x**2 * sp.exp(x), x**2)

print("3. ∫ ln(x²)·2 dx")
# Para essa, vamos usar u = ln(x²) e dv = 2
f = 2*sp.log(x**2)
u = sp.log(x**2)
dv = 2
du = sp.diff(u, x)
v = sp.integrate(dv, x)
resultado = u*v - sp.integrate(v*du, x)
print(f"∫ {f} dx")
print(f"u = {u}, dv = {dv} dx")
print(f"du = {du} dx, v = {v}")
print(f"= {u}·{v} - ∫ {v}·{du} dx")
print(f"= {resultado} + C\n")

# Versão interativa simples
def resolver_integral():
    expr = input("Digite a função: ")
    u = input("Digite u: ")
    try:
        integral_por_partes(sp.sympify(expr), sp.sympify(u))
    except:
        print("Erro! Verifique a sintaxe.")

# Descomente para testar:
# resolver_integral()
