section .text
    global procesar_valor

procesar_valor:
    push ebp
    mov ebp, esp

    sub esp, 4    ; espacio para int temporal

    fld dword [ebp+8]   ; cargar float
    fistp dword [esp]   ; convertir a int y guardar

    mov eax, [esp]      ; pasar a eax
    add eax, 1          ; suma 1

    add esp, 4          ; limpiar stack

    pop ebp
    ret

section .note.GNU-stack noalloc noexec nowrite progbits
