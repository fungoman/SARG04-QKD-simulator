def multi_qbits(mu, ymax=8192):
    e = 2.718281828459045
    if mu <= 0:
        return 0
    elif mu > 0:
        return abs(int(-ymax/(e) + (ymax*(1+1/(e)))/(1+pow(e, -0.987*(mu-1.133)))))

def info_gained_PNS(mu):
    e = 2.718281828459045
    ymax = 0.25
    if mu <= 0:
        return 0
    elif mu > 0:
        return abs(-ymax/(e) + ymax*(1+1/e)/(1+pow(e, -0.98*(mu-1.139))))

def QBER_IR(rho, QBER0):
    if rho < 0 or rho > 1:
        return 0
    else:
        return (0.328-QBER0)*rho + QBER0 +0.023

def key_rate_IR(rho, key_rate0):
    if rho < 0 or rho > 1:
        return 0
    else:
        return (0.12)*rho + key_rate0

def info_gained_IR(rho, QBER0):
    if rho < 0 or rho > 1:
        return 0
    else:
        return (0.328 - 0.5*QBER0)* rho + 0.022

if __name__ == "__main__":
    # Validation of the multi_qbits function
    mus = [0.1, 0.3, 0.5, 1, 1.5, 2, 3, 5]
    multi_qbits_obtained = [37, 301, 741, 2165, 3627, 4860, 6564, 7863]
    multi_qbits_obtained_val_avg = [38, 302, 739, 2167, 3617, 4871, 6557, 7860]

    print("Validation of the multi_qbits function:")
    print("\\hline")
    print("$\\mu$ & multi\\_qbits($\\mu$) & simulation average value & validation from \\textit{fake\\_Belem}\\\\")
    print("\\hline")
    for i, mu in enumerate(mus):
        print(f"{mu} & {multi_qbits(mu)} & {multi_qbits_obtained[i]} & {multi_qbits_obtained_val_avg[i]} \\\\")
    print("\\hline")
    print("\n")

    # Validation of the information gained formula
    info_gained_PNS_obtained_Aer = [0.0009, 0.0089, 0.0224, 0.0653, 0.1091, 0.1456, 0.1995, 0.24]
    info_gained_PNS_obtained_Rome = [0.0008, 0.0094, 0.0232, 0.066, 0.1112, 0.1491, 0.2009, 0.2371]
    info_gained_PNS_obtained_Athens = [0.0007, 0.0084, 0.0213, 0.0631, 0.1056, 0.1412, 0.1941, 0.2328]
    validation_ig_PNS = [0.0008, 0.0092, 0.0226, 0.0662, 0.11, 0.1481, 0.2005, 0.2397]

    print("Validation of the information gained formula in PNS:")
    print("\\hline")
    print("$\\mu$ & formula & validation from \\textit{fake\\_Belem}\\\\")
    print("\\hline")
    for i, mu in enumerate(mus):
        print(f"{mu} & {info_gained_PNS(mu):.4f} & {validation_ig_PNS[i]:.4f} \\\\")
    print("\\hline")
    print("\n")

    # Validation of QBER in intercept resend attack
    rhos = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1]
    QBER_IR_obtained_Aer = [0, 0.0496, 0.0907, 0.1311, 0.1705, 0.2015, 0.2305, 0.2592, 0.2853, 0.3105, 0.333]
    QBER_IR_obtained_Rome = [0.0405, 0.0837, 0.1263, 0.1635, 0.2011, 0.2246, 0.2578, 0.2809, 0.305, 0.327, 0.3561]
    QBER_IR_obtained_Athens = [0.0202, 0.0663, 0.1074, 0.1486, 0.1828, 0.2111, 0.2396, 0.271, 0.296, 0.32, 0.343]
    QBER_IRA_val_avg = [0.04302848871725578, 0.08544929420149075, 0.12194697710309271, 0.15895927902194723, 0.19190318601272224, 0.22835686219512763, 0.2593632373789269, 0.28633587576852493, 0.30765333642992687, 0.33280633552811273, 0.35337347935767094]

    QBER0_aer = 0
    QBER0_rome = 0.042
    QBER0_athens = 0.0213
    QBER0_val = 0.0399
    
    print("Validation of the QBER in intercept resend attack:")
    print("\\hline")
    print("$\\rho$ & formula (AER) & formula (Rome) & formula (Athens) & validation from \\textit{fake\\_Belem} & formula applied to validation back-end\\\\")
    print("\\hline")
    for i, rho in enumerate(rhos):
        print(f"{rho} & {QBER_IR(rho, QBER0_aer):.4f} & {QBER_IR(rho, QBER0_rome):.4f} & {QBER_IR(rho, QBER0_athens):.4f} & {QBER_IRA_val_avg[i]:.4f} & {QBER_IR(rho, QBER0_val):.4f}\\\\")
    print("\\hline")

    # Validation of key rate in intercept resend attack
    key_rate0_aer = 0.248
    key_rate0_Rome = 0.2581 
    key_rate0_Athens = 0.2528
    key_rate0_val = 0.2585

    key_rates_IRA_aer_avg = [0.2488, 0.2608, 0.2726, 0.2857, 0.2967, 0.3106, 0.3218, 0.3344, 0.3466, 0.359, 0.3722]
    key_rates_IRA_Rome_avg = [0.2591, 0.2705, 0.2831, 0.295, 0.3076, 0.3204, 0.3334, 0.3443, 0.3566, 0.3712, 0.3825]
    key_rates_IRA_Athens_avg = [0.2536, 0.2647, 0.2779, 0.2887, 0.3032, 0.315, 0.328, 0.3407, 0.3505, 0.3623, 0.375]
    key_rates_IRA_val_avg = [0.2582275390625, 0.271650390625, 0.2836279296875, 0.29517578125, 0.306689453125, 0.321376953125, 0.3332763671875, 0.3452587890625, 0.355634765625, 0.368095703125, 0.3808056640625]

    print("\nValidation of the key rate formula in intercept resend attack:")
    print("\\hline")
    print("$\\rho$ & formula (AER) & formula (Rome) & formula (Athens) & validation from \\textit{fake\\_Belem} & formula applied to validation back-end\\\\")
    print("\\hline")
    for i, rho in enumerate(rhos):
        print(f"{rho} & {key_rate_IR(rho, key_rate0_aer):.4f} & {key_rate_IR(rho, key_rate0_Rome):.4f} & {key_rate_IR(rho, key_rate0_Athens):.4f} & {key_rates_IRA_val_avg[i]:.4f} & {key_rate_IR(rho, key_rate0_val):.4f}\\\\")
    print("\\hline")

    # Validation of information gained in intercept resend attack
    info_gained_aer_avg = [0, 0.0487, 0.0929, 0.1269, 0.1694, 0.1991, 0.2317, 0.2564, 0.2852, 0.3073, 0.3374]
    info_gained_rome_avg = [0, 0.0444, 0.0874, 0.1258, 0.1589, 0.1912, 0.2189, 0.254, 0.2783, 0.3017, 0.3233]
    info_gained_athens_avg = [0, 0.0482, 0.0921, 0.1266, 0.1636, 0.1998, 0.2287, 0.2528, 0.285, 0.305, 0.33]
    info_gained_val_avg = [0.0, 0.046042689613865484, 0.0870308229456728, 0.12720207271625597, 0.160804298306316, 0.19159175450939203, 0.2194541055191979, 0.2532563120657958, 0.2808000020112903, 0.3000424964114968, 0.3276245008391442]

    print("\nValidation of the information gained formula in intercept resend attack:")
    print("\\hline")
    print("$\\rho$ & formula (AER) & formula (Rome) & formula (Athens) & validation from \\textit{fake\\_Belem} & formula applied to validation back-end\\\\")
    print("\\hline")
    for i, rho in enumerate(rhos):
        print(f"{rho} & {info_gained_IR(rho, QBER0_aer):.4f} & {info_gained_IR(rho, QBER0_rome):.4f} & {info_gained_IR(rho, QBER0_athens):.4f} & {info_gained_val_avg[i]:.4f} & {info_gained_IR(rho, QBER0_val):.4f}\\\\")
    print("\\hline")