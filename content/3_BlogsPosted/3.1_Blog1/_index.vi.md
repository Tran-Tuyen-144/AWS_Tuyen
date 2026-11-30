---
title: "HIGH AVAILABILITY (HA) VÀ FAULT TOLERANCE (FT): HAI KHÁI NIỆM GIỐNG NHAU NHƯNG KHÔNG HOÀN TOÀN GIỐNG NHAU TRONG AWS"
linkTitle: "Bài 1 – HA và FT trên AWS"
weight: 1
chapter: false
pre: "<b>3.1.</b> "
---

{{< blog_image file="ha_va_ft_tren_aws.png" alt="Sơ đồ so sánh High Availability và Fault Tolerance trên AWS" width="2048" height="1143" >}}

*Những điều tôi tìm hiểu được về tính sẵn sàng và khả năng chịu lỗi trong kiến trúc Cloud Computing.*

## 1. Một thắc mắc trong quá trình tìm hiểu AWS

Trong thời gian thực tập và tìm hiểu về Amazon Web Services (AWS), tôi có cơ hội tiếp cận nhiều kiến thức liên quan đến Cloud Computing, đặc biệt là cách thiết kế và vận hành một hệ thống sao cho ổn định, an toàn và có khả năng phục hồi khi xảy ra sự cố.

Có một điều tôi nhận thấy là trong các tài liệu về kiến trúc AWS, hai thuật ngữ High Availability (HA) và Fault Tolerance (FT) thường xuyên xuất hiện cùng nhau.

Ban đầu, tôi nghĩ rằng hai khái niệm này gần như giống nhau, bởi chúng đều hướng đến một mục tiêu chung: giúp hệ thống tiếp tục hoạt động khi có sự cố xảy ra.

Nhưng sau khi tìm hiểu kỹ hơn, tôi bắt đầu nhận ra rằng chúng không hoàn toàn giống nhau.

Một câu hỏi khiến tôi khá tò mò là:

**Một hệ thống đã đạt High Availability thì có đồng nghĩa với việc nó đã có Fault Tolerance hay không? Nếu không, sự khác biệt thực sự nằm ở đâu?**

Để trả lời câu hỏi này, tôi quyết định tìm hiểu từ bản chất của hai khái niệm và cách chúng được áp dụng trong kiến trúc AWS.

## 2. High Availability (HA) là gì?

High Availability, hay tính sẵn sàng cao, là khả năng duy trì hoạt động của hệ thống với thời gian gián đoạn ở mức thấp nhất có thể.

Nói đơn giản, mục tiêu của HA là giúp người dùng vẫn có thể truy cập và sử dụng dịch vụ trong phần lớn thời gian, ngay cả khi một thành phần trong hệ thống gặp sự cố.

Để đạt được điều đó, chúng ta không nên để toàn bộ ứng dụng phụ thuộc vào một máy chủ duy nhất. Thay vào đó, có thể triển khai nhiều máy chủ dự phòng (Redundancy), sử dụng Load Balancer để phân phối lưu lượng truy cập, đồng thời cấu hình Health Check để phát hiện máy chủ nào đang gặp vấn đề và ngừng gửi yêu cầu đến máy chủ đó.

Ngoài ra, Auto Scaling cũng có thể được sử dụng để tự động điều chỉnh số lượng tài nguyên khi lượng truy cập thay đổi.

**Ví dụ trên AWS:**

Giả sử một ứng dụng web được triển khai trên hai EC2 Instance thuộc hai Availability Zone (AZ) khác nhau.

Người dùng gửi yêu cầu đến hệ thống thông qua Application Load Balancer (ALB). ALB sẽ phân phối lưu lượng đến những EC2 Instance đang hoạt động bình thường.

Nếu một Instance gặp sự cố, ALB có thể phát hiện thông qua Health Check và ngừng chuyển yêu cầu đến máy chủ đó. Những máy chủ còn lại tiếp tục xử lý yêu cầu của người dùng.

Như vậy, hệ thống vẫn có thể hoạt động mà không cần phụ thuộc hoàn toàn vào một máy chủ duy nhất.

Đây là một cách triển khai High Availability khá phổ biến trên AWS.

## 3. Fault Tolerance (FT) là gì?

Nếu HA tập trung vào việc giảm thiểu thời gian gián đoạn thì Fault Tolerance, hay khả năng chịu lỗi, lại hướng đến một mục tiêu cao hơn: **hệ thống vẫn có thể tiếp tục thực hiện chức năng ngay cả khi một hoặc nhiều thành phần gặp sự cố.**

Điểm khác biệt nằm ở cách hệ thống được thiết kế để đối phó với lỗi.

Thay vì chờ một thành phần gặp sự cố rồi mới bắt đầu quá trình chuyển đổi, kiến trúc Fault Tolerant thường được thiết kế với các thành phần dự phòng, cơ chế đồng bộ dữ liệu và khả năng cô lập lỗi ngay từ đầu.

Hãy tưởng tượng một hệ thống có hai máy chủ cùng tham gia xử lý yêu cầu. Nếu một máy chủ bất ngờ ngừng hoạt động, máy chủ còn lại vẫn có thể tiếp tục phục vụ người dùng mà không cần chờ toàn bộ hệ thống khởi động lại.

Đây là một cách tiếp cận nhằm xây dựng Fault Tolerance.

Tất nhiên, có hai máy chủ không có nghĩa là hệ thống tự động đạt FT. Nếu cả hai cùng phụ thuộc vào một cơ sở dữ liệu duy nhất và cơ sở dữ liệu đó gặp sự cố thì toàn bộ ứng dụng vẫn có thể ngừng hoạt động.

Vì vậy, khả năng chịu lỗi cần được xem xét trên toàn bộ kiến trúc chứ không chỉ riêng từng máy chủ.

## 4. Vậy HA và FT thực sự khác nhau ở đâu?

Đây chính là phần giúp tôi hiểu rõ nhất hai khái niệm này.

Hãy tưởng tượng một ứng dụng đang phục vụ hàng nghìn người dùng. Bất ngờ, một máy chủ gặp sự cố.

- Với **High Availability**, hệ thống có thể phát hiện máy chủ bị lỗi, sau đó chuyển yêu cầu sang máy chủ khác. Quá trình này có thể mất một khoảng thời gian, khiến người dùng gặp gián đoạn ngắn.
- Với **Fault Tolerance**, hệ thống được thiết kế để tiếp tục xử lý chức năng ngay cả khi máy chủ gặp lỗi. Mục tiêu là hạn chế tối đa hoặc loại bỏ sự gián đoạn mà người dùng nhận thấy.

Tóm lại để dễ nhớ:

**HA là cố gắng giảm thời gian hệ thống ngừng hoạt động. FT là thiết kế hệ thống để lỗi của một thành phần không làm gián đoạn chức năng đang cung cấp.**

Điều đó cũng giải thích tại sao một hệ thống có thể đạt High Availability nhưng chưa chắc đã đạt Fault Tolerance.

Hai khái niệm này có thể cùng tồn tại trong một kiến trúc. FT thường đòi hỏi cơ chế dự phòng và phối hợp phức tạp hơn, nhưng mức độ đầu tư thực tế còn phụ thuộc vào yêu cầu của ứng dụng.

## 5. Ví dụ thực tế trên AWS: Amazon RDS Multi-AZ

Trong quá trình tìm hiểu, tôi thấy Amazon RDS Multi-AZ là một ví dụ khá dễ hiểu để phân biệt HA và FT.

Khi triển khai RDS Multi-AZ DB Instance Deployment, AWS duy trì một bản sao dự phòng (Standby) của cơ sở dữ liệu tại một Availability Zone khác.

Nếu cơ sở dữ liệu chính gặp sự cố, AWS sẽ thực hiện quá trình Failover để chuyển sang Standby Instance.

Nhờ vậy, ứng dụng có thể tiếp tục sử dụng cơ sở dữ liệu sau khi quá trình chuyển đổi hoàn tất.

Tuy nhiên, điều đáng chú ý là quá trình Failover vẫn có thể khiến kết nối cơ sở dữ liệu bị gián đoạn trong một khoảng thời gian. Ứng dụng cần có cơ chế kết nối lại để tiếp tục hoạt động.

Vậy nên, dù RDS Multi-AZ hỗ trợ High Availability rất tốt, không nên mặc định rằng nó đảm bảo Fault Tolerance theo nghĩa mọi thao tác đều diễn ra liên tục, không có bất kỳ gián đoạn nào.

Một điểm tôi cũng tìm hiểu thêm là RDS Multi-AZ DB Instance Deployment không sử dụng Standby Instance để tăng khả năng đọc. Nếu muốn mở rộng khả năng đọc, có thể cân nhắc Read Replica.

## 6. AWS cung cấp những dịch vụ nào hỗ trợ HA và FT?

Khi tìm hiểu sâu hơn, tôi nhận thấy AWS có khá nhiều dịch vụ có thể kết hợp để xây dựng kiến trúc có tính sẵn sàng cao và khả năng chịu lỗi.

Chẳng hạn, Amazon EC2 kết hợp với Auto Scaling giúp triển khai nhiều máy chủ và tự động thay thế hoặc bổ sung Instance khi cần thiết. Trong khi đó, Elastic Load Balancing giúp phân phối lưu lượng truy cập đến những máy chủ đang hoạt động bình thường.

Đối với dữ liệu, Amazon RDS Multi-AZ hỗ trợ cơ chế dự phòng và Failover cho cơ sở dữ liệu. Amazon S3 Replication lại cho phép sao chép dữ liệu giữa các bucket, thậm chí giữa các Region thông qua Cross-Region Replication.

Ngoài ra, Amazon Route 53 cũng có thể hỗ trợ định tuyến DNS, Health Check và chuyển hướng lưu lượng trong những kiến trúc có nhiều Region.

Tuy nhiên, có một điều cần lưu ý: sử dụng những dịch vụ này không đồng nghĩa với việc toàn bộ hệ thống tự động có Fault Tolerance.

Ví dụ, dù ứng dụng đã có hai EC2 Instance ở hai AZ, nhưng nếu cả hai cùng phụ thuộc vào một cơ sở dữ liệu duy nhất không có phương án dự phòng thì hệ thống vẫn tồn tại điểm lỗi đơn (Single Point of Failure).

Điều quan trọng là phải thiết kế khả năng chịu lỗi trên toàn bộ hệ thống, từ tầng ứng dụng, mạng cho đến cơ sở dữ liệu và lưu trữ.

## 7. Không phải hệ thống nào cũng cần Fault Tolerance?

Sau khi hiểu được sự khác biệt giữa HA và FT, tôi bắt đầu có thêm một thắc mắc: Nếu Fault Tolerance tốt hơn về khả năng duy trì hoạt động khi xảy ra lỗi thì tại sao không triển khai FT cho tất cả hệ thống?

Câu trả lời nằm ở chi phí và yêu cầu thực tế.

Không phải ứng dụng nào cũng cần duy trì hoạt động liên tục trong mọi tình huống. Việc xây dựng kiến trúc có khả năng chịu lỗi cao có thể đòi hỏi nhiều tài nguyên dự phòng, cơ chế đồng bộ phức tạp và công sức vận hành lớn hơn.

Ví dụ, nếu xét một API Node.js phục vụ chức năng tra cứu sách trong một hệ thống thư viện trực tuyến, việc triển khai nhiều EC2 Instance kết hợp Load Balancer và Auto Scaling có thể đã đáp ứng tốt yêu cầu High Availability. Một khoảng thời gian gián đoạn ngắn trong quá trình chuyển đổi máy chủ có thể vẫn nằm trong mức chấp nhận được.

Ngược lại, đối với hệ thống xử lý thanh toán hoặc giao dịch tài chính, yêu cầu về tính liên tục và tính nhất quán của dữ liệu thường cao hơn rất nhiều. Khi đó, kiến trúc cần được thiết kế với các cơ chế dự phòng, phục hồi và kiểm soát lỗi chặt chẽ hơn.

Để xác định mức độ phù hợp, doanh nghiệp thường quan tâm đến hai chỉ số:

**RTO (Recovery Time Objective):** Thời gian gián đoạn tối đa mà hệ thống có thể chấp nhận trước khi cần khôi phục hoạt động.

**RPO (Recovery Point Objective):** Mức độ mất dữ liệu tối đa có thể chấp nhận, được tính theo khoảng thời gian dữ liệu.

Hai chỉ số này giúp xác định doanh nghiệp cần đầu tư bao nhiêu cho việc dự phòng và phục hồi hệ thống.

## 8. Kết luận: Điều tôi rút ra sau khi tìm hiểu

Sau khi tìm hiểu về High Availability và Fault Tolerance, tôi nhận ra rằng hai khái niệm này tuy có mục tiêu tương đồng nhưng không thể xem là một.

High Availability giúp hệ thống giảm thiểu thời gian gián đoạn và nhanh chóng khôi phục hoạt động khi xảy ra sự cố.

Trong khi đó, Fault Tolerance hướng đến khả năng duy trì chức năng của hệ thống ngay cả khi một hoặc nhiều thành phần gặp lỗi.

Vì vậy, một hệ thống có thể đạt High Availability nhưng chưa chắc đã đạt Fault Tolerance.

Điều quan trọng khi thiết kế kiến trúc trên AWS không phải là sử dụng càng nhiều dịch vụ dự phòng càng tốt, mà là hiểu rõ yêu cầu của hệ thống để lựa chọn giải pháp phù hợp.

Qua chủ đề này, tôi hiểu thêm rằng xây dựng một hệ thống Cloud không chỉ dừng lại ở việc triển khai các dịch vụ để ứng dụng hoạt động, mà còn phải tính đến những tình huống có thể xảy ra trong quá trình vận hành.

**Một hệ thống tốt không chỉ cần hoạt động ổn định khi mọi thứ bình thường, mà còn cần được thiết kế để ứng phó khi sự cố xảy ra.**

## tài liệu tham khảo

1. AWS Well-Architected Framework – Reliability Pillar: https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html
2. AWS Global Infrastructure: [https://aws.amazon.com/about-aws/global-infrastructure/](https://aws.amazon.com/about-aws/global-infrastructure/)
3. Amazon RDS Multi-AZ Deployments: [https://docs.aws.amazon.com/.../Use.../Concepts.MultiAZ.html](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html)
4. Disaster Recovery of Workloads on AWS: [https://docs.aws.amazon.com/.../disaster.../welcome.html](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/welcome.html)
5. Amazon S3 Replication: [https://docs.aws.amazon.com/.../userguide/replication.html](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)

[**#AWS**](https://www.facebook.com/hashtag/aws) [**#AmazonWebServices**](https://www.facebook.com/hashtag/amazonwebservices) [**#CloudComputing**](https://www.facebook.com/hashtag/cloudcomputing) [**#HighAvailability**](https://www.facebook.com/hashtag/highavailability) [**#FaultTolerance**](https://www.facebook.com/hashtag/faulttolerance) [**#AWSLearning**](https://www.facebook.com/hashtag/awslearning) [**#CloudArchitecture**](https://www.facebook.com/hashtag/cloudarchitecture)
