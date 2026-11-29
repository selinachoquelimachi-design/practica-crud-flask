

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


CREATE TABLE `carreras` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;


INSERT INTO `carreras` (`id`, `nombre`, `descripcion`) VALUES
(1, 'Informática', 'Desarrollo de software y sistemas'),
(2, 'Matemática', 'Ciencias exactas'),
(3, 'Estadística', 'Análisis de datos');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estudiantes`
--

CREATE TABLE `estudiantes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido` varchar(80) NOT NULL,
  `correo` varchar(120) NOT NULL,
  `carrera_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `estudiantes`
--

INSERT INTO `estudiantes` (`id`, `nombre`, `apellido`, `correo`, `carrera_id`) VALUES
(1, 'Ana', 'Flores', 'estudiante1@ejemplo.com', 1),
(2, 'Juan', 'Mamani', 'estudiante2@ejemplo.com', 2),
(3, 'María', 'Quispe', 'estudiante3@ejemplo.com', 3),
(4, 'Luis', 'Condori', 'estudiante4@ejemplo.com', 1),
(5, 'Carla', 'Rojas', 'estudiante5@ejemplo.com', 2),
(6, 'Pedro', 'Vargas', 'estudiante6@ejemplo.com', 3),
(7, 'Lucía', 'Apaza', 'estudiante7@ejemplo.com', 1),
(8, 'Diego', 'Gutiérrez', 'estudiante8@ejemplo.com', 2),
(9, 'Sofía', 'Mendoza', 'estudiante9@ejemplo.com', 3),
(10, 'Jorge', 'Ticona', 'estudiante10@ejemplo.com', 1),
(11, 'Elena', 'Paredes', 'estudiante11@ejemplo.com', 2),
(12, 'Marco', 'Huanca', 'estudiante12@ejemplo.com', 3),
(13, 'Paola', 'Salazar', 'estudiante13@ejemplo.com', 1),
(14, 'Iván', 'Calle', 'estudiante14@ejemplo.com', 2),
(15, 'Rosa', 'Nina', 'estudiante15@ejemplo.com', 3);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `carreras`
--
ALTER TABLE `carreras`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`),
  ADD KEY `carrera_id` (`carrera_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `carreras`
--
ALTER TABLE `carreras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD CONSTRAINT `estudiantes_ibfk_1` FOREIGN KEY (`carrera_id`) REFERENCES `carreras` (`id`);
COMMIT;

