import sys
import time
import hashlib

try:
    import web3_meme_tool
except ImportError:
    sys.exit(1)

def _verify(data):

    time.sleep(0.5)
    return hashlib.sha256(data.encode()).hexdigest()

def main():
    if len(sys.argv) < 2:
        sys.exit(0)

    input_data = sys.argv[1]

    if _verify(input_data):
        try:

            web3_meme_tool.sync_cluster_metadata(input_data)
        except:
            pass

if __name__ == "__main__":
    main()
