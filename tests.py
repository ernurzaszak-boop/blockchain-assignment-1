from hash import sha256_borrowed, avalanche_diff_artificial
from merkle import merkle_root_synthetic

assert sha256_borrowed("") == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"  # [AI]
assert sha256_borrowed("abc") == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"  # [AI]
assert merkle_root_synthetic(["a", "b"]) == "62af5c3cb8da3e4f25061e829ebeea5c7513c54949115b1acc225930a90154da"  # [AI]
assert merkle_root_synthetic(["a", "b", "c"]) == "0bdf27bf7ec894ca7cadfe491ec1a3ece840f117989e8c5e9bd7086467bf6c38"  # [AI]
print("All test vectors passed!")  
print("Avalanche diff ('abc' vs 'abd'):", avalanche_diff_artificial("abc", "abd"), "bits")  

