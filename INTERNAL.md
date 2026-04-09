# To build

- Remove the dist
- Run
  > python -m build
  > twine upload --repository testpypi dist/\* --verbose
- Once we have the Green light to publish
  > twine upload dist/\*
