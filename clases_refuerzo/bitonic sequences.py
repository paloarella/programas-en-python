""" MOD = 10**9 + 7
MAX = 300_001

# dp[i] = número de secuencias no decrecientes que suman i
dp = [0] * MAX
dp[0] = 1

# Precomputar dp usando particiones
for num in range(1, MAX):
    for i in range(num, MAX):
        dp[i] = (dp[i] + dp[i - num]) % MOD

# Calcular secuencias bitónicas para cada N
bitonic = [0] * MAX
for n in range(1, MAX):
    for peak in range(1, n + 1):
        left = dp[peak]  # subida
        right = dp[n - peak]  # bajada
        bitonic[n] = (bitonic[n] + left * right) % MOD

# Entrada
M = int(input())
for i in range(1, M + 1):
    print(bitonic[i])
"""
 
def contar_bitonicas(N):
    memo = {}

    def dfs(suma, anterior, subiendo, usado):
        if suma == N:
            return 1
        if (suma, anterior, subiendo) in memo:
            return memo[(suma, anterior, subiendo)]
        total = 0
        for x in range(1, N - suma + 1):
            if (subiendo and x >= anterior) or (not subiendo and x <= anterior):
                total += dfs(suma + x, x, subiendo, True)
            if subiendo and x < anterior:
                total += dfs(suma + x, x, False, True)
        memo[(suma, anterior, subiendo)] = total
        return total

    return dfs(0, 0, True, False)

M = int(input("Ingresa M: "))
for n in range(1, M + 1):
    print(contar_bitonicas(n))
