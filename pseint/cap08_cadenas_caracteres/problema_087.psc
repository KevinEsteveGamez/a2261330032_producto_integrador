// Problema 87: Nombre y apellido en mayuscula separados por coma
// Capitulo 8: Cadenas de caracteres

Algoritmo Problema087
    // Variables
    Definir nom, ape, nom_ape Como Cadena;

    // Entrada
    Escribir Sin Saltar "Nombre: ";
    Leer nom;
    Escribir Sin Saltar "Apellido: ";
    Leer ape;

    // Proceso
    nom_ape <- Mayusculas(Concatenar(Concatenar(nom, ", "), ape));

    // Salida
    Escribir "";
    Escribir "Nombre y Apellido: ", nom_ape;
FinAlgoritmo
