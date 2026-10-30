DRAFTS := draft-liao-cose-sm-algorithms

all: $(DRAFTS:=.txt) $(DRAFTS:=.html)

examples: tools/gen_examples.py tools/check.sh
	python3 -I tools/gen_examples.py examples
	sh tools/check.sh examples

%.txt %.html: %.md examples
	kdrfc -h -t $<

# Build xml/txt/html from the md and the existing example files only.
draft:
	for d in $(DRAFTS); do kdrfc -h -t $$d.md || exit 1; done

clean:
	rm -f $(DRAFTS:=.xml) $(DRAFTS:=.txt) $(DRAFTS:=.html)

.PHONY: all examples draft clean
