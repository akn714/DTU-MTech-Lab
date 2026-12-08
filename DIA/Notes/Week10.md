### Encoder-Decoder
Working:
1. Input image enters the encoder.
2. Downsampling reduces height and width.
3. Bottleneck captures important information.
4. Decoder upsamples the features.
5. Final output is reconstructed.

Example:
$
[
256\times256 \rightarrow 128\times128
\rightarrow64\times64\rightarrow128\times128
\rightarrow256\times256
]
$

### Freeze vs Fine-Tune: Decision Table

| Dataset size | Domain similarity | Recommended strategy |
|---|---|---|
| Small | Similar | Freeze backbone; train head |
| Small | Far | Freeze early layers; consider classical features |
| Large | Similar | Fine-tune everything with gentle updates |
| Large | Far | Fine-tune from early checkpoints or train from scratch |

### 6. Autoencoder vs U-Net vs Residual Network

| Feature | Autoencoder | U-Net | Residual Network |
|---|---|---|---|
| Main purpose | Compression and reconstruction | Detailed reconstruction | Easier deep learning |
| Structure | Encoder + Decoder | Encoder + Decoder + skips | Residual blocks |
| Skip connections | Not necessary | Yes, concatenation | Yes, usually addition |
| Main benefit | Learns compact representation | Preserves spatial details | Improves optimisation |
| Common use | Compression, reconstruction | Segmentation, restoration | Classification, restoration |