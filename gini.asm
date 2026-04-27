section .text
    global procesar_gini

procesar_gini:
    push ebp
    mov ebp, esp

    mov eax, [ebp+8]   ; recibe el valor gini

    add eax, 1         ; suma 1

    pop ebp
    ret

section .note.GNU-stack noalloc noexec nowrite progbits

