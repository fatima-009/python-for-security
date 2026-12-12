# Looping Over a Dictionary

## 1. Why loop over a dictionary?

Looping lets you **access and process the key-value pairs**, for example to update values or apply some logic. The examples use a dictionary of services and their port numbers:

```python
ports = {
    'ssh': 22,
    'http': 80,
    'https': 443,
    'mysql': 3306,
}
```

The `values()`, `keys()` and `items()` methods return **view objects** that can be used directly in a `for` loop.

---

## 2. Looping over values

Use `values()`. The loop variable takes **one value per iteration**.

```python
for port in ports.values():
    print(port)
```

```
22
80
443
3306
```

---

## 3. Looping over keys

Use `keys()`, or loop over the **dictionary itself**. Both give the keys.

```python
for service in ports.keys():
    print(service)

# Or

for service in ports:
    print(service)
```

```
ssh
http
https
mysql
```

---

## 4. Looping over key-value pairs

Use `items()`. With one loop variable, each item is a **tuple**:

```python
for item in ports.items():
    print(item)
```

```
('ssh', 22)
('http', 80)
('https', 443)
('mysql', 3306)
```

With **two loop variables**, the tuple is unpacked. The **key comes first**, then the value.

```python
for service, port in ports.items():
    print(service, port)
```

```
ssh 22
http 80
https 443
mysql 3306
```

---

## 5. Changing every value

To change values, loop over `items()` and **reassign** each key. Here is a 20% reduction of a risk score, rounded to an integer:

```python
risk = {'ssh': 10, 'http': 40, 'https': 25, 'mysql': 90}

for service, score in risk.items():
    risk[service] = round(score * 0.8)

print(risk)
# {'ssh': 8, 'http': 32, 'https': 20, 'mysql': 72}
```

Changing the **value of an existing key** while looping is fine. But adding or deleting **keys** during the loop raises an error:

```python
for service in ports:
    ports['new'] = 1
# RuntimeError: dictionary changed size during iteration
```

To add or remove keys safely, loop over a copy such as `list(ports)`.

---

## 6. `enumerate()`: adding a counter

`enumerate()` gives each item a **counter** (an index). It starts at `0` by default.

### With keys

```python
for item in enumerate(ports):
    print(item)
```

```
(0, 'ssh')
(1, 'http')
(2, 'https')
(3, 'mysql')
```

Usually the tuple is unpacked into two loop variables:

```python
for index, service in enumerate(ports):
    print(index, service)
```

```
0 ssh
1 http
2 https
3 mysql
```

### With values

```python
for index, port in enumerate(ports.values()):
    print(index, port)
```

```
0 22
1 80
2 443
3 3306
```

### With items

```python
for index, item in enumerate(ports.items()):
    print(index, item)
```

```
0 ('ssh', 22)
1 ('http', 80)
2 ('https', 443)
3 ('mysql', 3306)
```

Here `item` is still a tuple of the key and the value.

---

## 7. Changing the starting count

Pass the starting number as the **second argument**. This works with every version above.

```python
for index, item in enumerate(ports.items(), 1):
    print(index, item)
```

```
1 ('ssh', 22)
2 ('http', 80)
3 ('https', 443)
4 ('mysql', 3306)
```

### Unpacking everything (extra)

To get the counter, the key and the value as **three separate variables**, put parentheses around the pair:

```python
for index, (service, port) in enumerate(ports.items(), 1):
    print(index, service, port)
```

```
1 ssh 22
2 http 80
3 https 443
4 mysql 3306
```

---

## 8. Summary table

| Goal | Loop | Loop variable(s) |
|------|------|------------------|
| Values only | `for v in d.values():` | value |
| Keys only | `for k in d:` or `d.keys()` | key |
| Key-value tuples | `for item in d.items():` | `(key, value)` tuple |
| Key and value separately | `for k, v in d.items():` | key, value |
| Change values | `d[k] = new` inside `items()` loop | key, value |
| With a counter | `for i, k in enumerate(d):` | index, key |
| Counter with values | `for i, v in enumerate(d.values()):` | index, value |
| Counter with pairs | `for i, item in enumerate(d.items(), 1):` | index, `(key, value)` tuple |
| Counter, key and value | `for i, (k, v) in enumerate(d.items()):` | index, key, value |

---

## 9. Why this matters in cybersecurity

- **Printing a scan report** from a dictionary of hosts and open ports.
- **Updating scores**, such as lowering or raising a risk value for each service.
- **Checking each entry** in a dictionary of login attempts per IP address.
- **Numbering findings** in a report with `enumerate()`.