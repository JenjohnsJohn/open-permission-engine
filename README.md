# open-permission-engine

Resolve conflicting role grants with explicit deny precedence.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Use `permit("read", [(["read"],[]),([],["read"])])` from app.py to deny a conflicting grant. Repeated grants leave the result unchanged.

## Limitations

Exact action names in trusted allow and deny lists. Tenant and object checks are separate.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
