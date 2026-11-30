# Actividad 5.1. Informe de gobernanza de IA responsable.
#
#   make pdf       compone main.pdf con LuaLaTeX y Biber
#   make palabras  cuenta las palabras del informe (debe ir de 750 a 1000)
#   make check     verifica avisos, rayas y páginas
#   make clean     borra los intermedios (main.pdf NO se borra)

.PHONY: pdf palabras check clean

pdf: main.pdf

main.pdf: main.tex referencias.bib
	lualatex -interaction=nonstopmode -halt-on-error main.tex
	biber main
	lualatex -interaction=nonstopmode -halt-on-error main.tex
	lualatex -interaction=nonstopmode -halt-on-error main.tex

# Cuenta el texto de las cinco secciones (sin portada, figuras ni referencias).
palabras:
	@texcount -sub=section -utf8 -nocol main.tex | grep -E 'Section|Words in text|Words in headers'

check:
	@if grep -n -e '—' -e '---' main.tex; then echo "hay rayas"; else echo "sin rayas"; fi
	@if grep -E 'Warning|undefined|Overfull|Error' main.log; then \
	  echo "la composición dejó avisos"; else echo "composición sin avisos"; fi
	@pdfinfo main.pdf | grep -E '^(Pages|File size)'

clean:
	rm -f main.aux main.bbl main.bcf main.blg main.log main.out main.run.xml main.toc
