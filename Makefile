
PYTHON_OUTPUT=.python-version
OS_OUTPUT=.os-version

get-data: $(PYTHON_OUTPUT) $(OS_OUTPUT)

$(PYTHON_OUTPUT):
	python --version > $(PYTHON_OUTPUT)

$(OS_OUTPUT):
	cat /etc/os-release | grep PRETTY_NAME | sed 's/PRETTY_NAME="//g' | sed 's/"//g' > $(OS_OUTPUT)


.PHONY: clean

clean:
	rm -rf $(PYTHON_OUTPUT) $(OS_OUTPUT)
