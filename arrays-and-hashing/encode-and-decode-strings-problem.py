"""
LeetCode #271 - Encode and Decode Strings
Difficulty: Medium
Category: Arrays & Hashing
URL: https://leetcode.com/problems/encode-and-decode-strings/

QUESTION:
    Design an algorithm to encode a list of strings to a single string and decode it back.
"""

class Codec:
    """
    Length-prefix encoding

    LeetCode design/data-structure implementation.
    """

    def encode(self, strs: list[str]) -> str:
        """
        Solve 'Encode and Decode Strings' using the encode approach.

        Args:
            strs: List of strings to process.

        Returns:
            String result for the problem.

        Note:
            Method of `Codec`.
        """
        parts = []  # Encoded chunks
        for s in strs:  # Each string
            parts.append(f"{len(s)}#{s}")  # length#content
        return "".join(parts)  # Single string

    def decode(self, s: str) -> list[str]:
        """
        Solve 'Encode and Decode Strings' using the decode approach.

        Args:
            s: Input string.

        Returns:
            List of strings matching the problem output.

        Note:
            Method of `Codec`.
        """
        result = []  # Recovered strings
        i = 0  # Read pointer
        while i < len(s):  # Parse chunks
            j = s.find("#", i)  # End of length prefix
            length = int(s[i:j])  # String length
            i = j + 1  # Start of content
            result.append(s[i : i + length])  # Extract string
            i += length  # Move to next chunk
        return result


# Best solution alias — used when this file is run directly
Codec = Codec

if __name__ == "__main__":
    print("Running BEST solution: Codec\n")
    codec = Codec()
    original = ["hello", "world", "a#b", ""]
    encoded = codec.encode(original)
    decoded = codec.decode(encoded)
    status = "PASS" if decoded == original else "FAIL"
    print(f"  encode/decode -> {decoded}  [{status}]")
