# JWT – JSON Web Token

## 1. What is JWT?

JWT stands for **JSON Web Token**.

It is a compact, self-contained way to securely transmit information between two parties as a JSON object.

JWT is commonly used for authentication and authorization.

**How it works:**
1. The client sends login credentials to the server.
2. The server validates the credentials.
3. The server creates a JWT and sends it to the client.
4. The client sends the token with subsequent API requests.
5. The server validates the token before allowing access to protected resources.

## 2. Structure of a JWT

A JWT consists of three parts separated by dots:

```text
aaaaa.bbbbb.ccccc
```

The three parts are:

1. Header
2. Payload
3. Signature

## 3. JWT Header

The header is the first part of the JWT.

It contains two properties:

- `alg` – The signing algorithm used, such as HS256.
- `typ` – The token type, usually JWT.

Example:

```json
{
  "alg": "HS256",
  "typ": "JWT"
}
```

The header is Base64URL-encoded.

## 4. JWT Payload

The payload is the second part of the JWT.

It contains the actual information, represented as claims.

There are three types of claims:

- **Registered claims:** Predefined claims such as `sub` (subject), `exp` (expiration time), and `iat` (issued at).
- **Public claims:** Claims with names intended to be publicly understood.
- **Private claims:** Custom claims agreed upon between the parties.

Example:

```json
{
  "sub": "1",
  "name": "John",
  "given_name": "John",
  "family_name": "Smith",
  "email": "john@example.com",
  "admin": false
}
```

We can also include an expiration time using the `exp` claim.

**Important:** The payload is encoded, not encrypted. Anyone who has the token can decode and read its contents. Never store passwords or sensitive information in the payload.

## 5. JWT Signature

The signature is the third and final part of the JWT.

It is created using:
- The encoded header.
- The encoded payload.
- A secret key.
- The signing algorithm.

The signature helps the server verify that the token has not been modified.

The secret key is stored securely on the server and should never be shared with the client.

## 6. Encoding and Decoding JWT

- **Encoding:** Creates a JWT from the header, payload, and signature.
- **Decoding:** Reads the header and payload from the token.
- **Verification:** Checks the signature to confirm that the token is valid.

Decoding alone does not prove that a token is trustworthy. The server must verify its signature and validate its claims, including expiration.

## Key Takeaways

- JWT stands for JSON Web Token.
- JWT has three parts: Header, Payload, and Signature.
- Header identifies the signing algorithm and token type.
- Payload contains claims and user-related information.
- Signature helps detect token modifications.
- Tokens can have an expiration time.
- The server validates the token before granting access to protected APIs.

**Reference:** [JWT Introduction – jwt.io](https://jwt.io/introduction)

# JWT Example

A JWT consists of three parts separated by dots:

```text
xxxxx.yyyyy.zzzzz
```

**1. Header**

```json
{
  "alg": "HS256",
  "typ": "JWT"
}
```

**2. Payload**

```json
{
  "sub": "1",
  "username": "john",
  "email": "john@example.com",
  "role": "user",
  "exp": 1796752800
}
```

**3. Signature**

```text
HMACSHA256(
  base64UrlEncode(header) + "." +
  base64UrlEncode(payload),
  secret_key
)
```

**Complete JWT format:**

```text
Header.Payload.Signature
```

The header and payload are Base64URL-encoded. The signature is generated using the encoded header, encoded payload, and server-side secret key.