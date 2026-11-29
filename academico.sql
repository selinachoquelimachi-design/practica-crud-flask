CREATE DATABASE IF NOT EXISTS academico CHARACTER SET utf8mb4;
USE academico;

CREATE TABLE carreras (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion VARCHAR(255)
) ENGINE=InnoDB;

CREATE TABLE estudiantes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(80) NOT NULL,
    apellido VARCHAR(80) NOT NULL,
    correo VARCHAR(120) NOT NULL UNIQUE,
    carrera_id INT NOT NULL,
    FOREIGN KEY (carrera_id) REFERENCES carreras(id)
) ENGINE=InnoDB;

INSERT INTO carreras (nombre, descripcion) VALUES
('Informática', 'Desarrollo de software y sistemas'),
('Matemática', 'Ciencias exactas'),
('Estadística', 'Análisis de datos');

INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) VALUES
('Ana', 'Flores', 'estudiante1@ejemplo.com', 1),
('Juan', 'Mamani', 'estudiante2@ejemplo.com', 2),
('María', 'Quispe', 'estudiante3@ejemplo.com', 3),
('Luis', 'Condori', 'estudiante4@ejemplo.com', 1),
('Carla', 'Rojas', 'estudiante5@ejemplo.com', 2),
('Pedro', 'Vargas', 'estudiante6@ejemplo.com', 3),
('Lucía', 'Apaza', 'estudiante7@ejemplo.com', 1),
('Diego', 'Gutiérrez', 'estudiante8@ejemplo.com', 2),
('Sofía', 'Mendoza', 'estudiante9@ejemplo.com', 3),
('Jorge', 'Ticona', 'estudiante10@ejemplo.com', 1),
('Elena', 'Paredes', 'estudiante11@ejemplo.com', 2),
('Marco', 'Huanca', 'estudiante12@ejemplo.com', 3),
('Paola', 'Salazar', 'estudiante13@ejemplo.com', 1),
('Iván', 'Calle', 'estudiante14@ejemplo.com', 2),
('Rosa', 'Nina', 'estudiante15@ejemplo.com', 3);
