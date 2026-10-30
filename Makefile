DRAFTS := draft-liao-cose-sm-algorithms draft-liao-cose-sm-algorithms-cose-only

all: $(DRAFTS:=.txt) $(DRAFTS:=.html)

examples: tools/gen_examples.py tools/check.sh
	python3 -I tools/gen_examples.py examples
	sh tools/check.sh examples

%.txt %.html: %.md examples
	kdrfc -h -t $<

clean:
	rm -f $(DRAFTS:=.xml) $(DRAFTS:=.txt) $(DRAFTS:=.html)

.PHONY: all examples clean
